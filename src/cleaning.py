import re
import pandas as pd


# ── salary parser ──────────────────────────────────────────────────────────────

def parse_salary_to_lpa(value):
    v = str(value).lower().strip().replace(',', '')

    # can't use undisclosed rows — target can't be imputed
    if 'not disclosed' in v or 'not disclose' in v:
        return None

    nums = re.findall(r'\d+\.?\d*', v)
    if not nums:
        return None

    nums = [float(n) for n in nums]

    # raw rupee values (e.g. 50000) → convert to lakhs
    nums = [n / 100000 if n > 100 else n for n in nums]

    # average the range (e.g. "3-6 Lacs" → 4.5)
    return round(sum(nums) / len(nums), 2)


# ── experience parser ──────────────────────────────────────────────────────────

def parse_experience_to_years(value):
    v = str(value).lower().strip()

    if 'fresher' in v:
        return 0.0

    nums = re.findall(r'\d+\.?\d*', v)
    if not nums:
        return None

    nums = [float(n) for n in nums]
    return round(sum(nums) / len(nums), 1)


# ── title consolidation ────────────────────────────────────────────────────────

def map_job_title(title):
    t = str(title).lower()

    if any(k in t for k in ['machine learning', 'ml engineer', 'ai engineer', 'deep learning', 'nlp engineer', 'computer vision', 'artificial intelligence']):
        return 'ML Engineer'
    if any(k in t for k in ['data scientist', 'data science']):
        return 'Data Scientist'
    if any(k in t for k in ['data engineer', 'etl', 'data pipeline', 'spark engineer', 'hadoop', 'big data']):
        return 'Data Engineer'
    if any(k in t for k in ['data analyst', 'business analyst', 'bi analyst', 'analytics analyst', 'reporting analyst']):
        return 'Data Analyst'
    if any(k in t for k in ['full stack', 'fullstack', 'full-stack', 'mern', 'mean stack']):
        return 'Full Stack Developer'
    if any(k in t for k in ['frontend', 'front end', 'front-end', 'react', 'angular', 'vue', 'ui developer', 'ui engineer']):
        return 'Frontend Developer'
    if any(k in t for k in ['backend', 'back end', 'back-end', 'node.js', 'django', 'spring boot', 'java developer', 'dot net', '.net developer', 'python developer']):
        return 'Backend Developer'
    if any(k in t for k in ['software engineer', 'software developer', 'sde ', 'sde-', 'software development engineer']):
        return 'Software Engineer'
    if any(k in t for k in ['devops', 'dev ops', 'site reliability', 'sre ', 'cloud engineer', 'infrastructure engineer', 'platform engineer']):
        return 'DevOps Engineer'
    if any(k in t for k in ['qa ', 'quality assurance', 'test engineer', 'automation tester', 'manual tester', 'sdet', 'quality engineer', 'testing engineer']):
        return 'QA Engineer'
    if any(k in t for k in ['network engineer', 'network administrator', 'network technician', 'cisco', 'ccna', 'ccnp']):
        return 'Network Engineer'
    if any(k in t for k in ['security engineer', 'cybersecurity', 'information security', 'infosec', 'soc analyst', 'penetration']):
        return 'Security Engineer'
    if any(k in t for k in ['dba', 'database admin', 'database engineer', 'sql developer', 'oracle dba', 'mysql']):
        return 'Database Administrator'
    if any(k in t for k in ['product manager', 'product owner', 'program manager', 'project manager']):
        return 'Product Manager'
    if any(k in t for k in ['graphic design', 'ui/ux', 'ux designer', 'ui designer', 'visual design', 'product design']):
        return 'Designer'
    if any(k in t for k in ['sales', 'business development', 'account executive', 'account manager', 'bdm', 'bde']):
        return 'Sales & BD'
    if any(k in t for k in ['customer support', 'customer service', 'customer success', 'customer care', 'voice process', 'bpo', 'helpdesk']):
        return 'Customer Support'
    if any(k in t for k in ['human resource', 'hr ', ' hr', 'recruiter', 'talent acquisition']):
        return 'HR'
    if any(k in t for k in ['accountant', 'finance', 'accounting', 'chartered accountant', 'tax', 'audit']):
        return 'Finance & Accounting'
    if any(k in t for k in ['marketing', 'digital marketing', 'seo', 'social media', 'content writer', 'brand']):
        return 'Marketing'

    return 'Other'


# ── location consolidation ─────────────────────────────────────────────────────

def map_location(loc):
    l = str(loc).lower()

    if 'remote' in l:                            return 'Remote'
    if 'bangalore' in l or 'bengaluru' in l:     return 'Bangalore'
    if 'hyderabad' in l or 'secunderabad' in l:  return 'Hyderabad'
    if 'pune' in l:                              return 'Pune'
    if 'chennai' in l:                           return 'Chennai'
    if 'mumbai' in l or 'navi mumbai' in l:      return 'Mumbai'
    if 'gurgaon' in l or 'gurugram' in l:        return 'Gurgaon'
    if 'noida' in l:                             return 'Noida'
    if 'delhi' in l:                             return 'Delhi'
    if 'kolkata' in l:                           return 'Kolkata'
    if 'ahmedabad' in l:                         return 'Ahmedabad'
    if 'jaipur' in l:                            return 'Jaipur'
    if 'kochi' in l or 'cochin' in l:            return 'Kochi'
    if 'coimbatore' in l:                        return 'Coimbatore'
    if 'indore' in l:                            return 'Indore'

    return 'Other'


# ── main load + clean function ─────────────────────────────────────────────────

def load_and_clean(path):
    df = pd.read_csv(path)
    print(f'Loaded: {df.shape}')

    # parse target first — drop rows we can't use immediately
    df['salary_lpa'] = df['salary'].apply(parse_salary_to_lpa)
    df = df.dropna(subset=['salary_lpa']).copy()
    print(f'After dropping undisclosed salary: {df.shape}')

    # parse experience
    df['experience_years'] = df['experience'].apply(parse_experience_to_years)

    # consolidate high-cardinality categoricals
    df['job_title']   = df['title'].apply(map_job_title)
    df['location']    = df['location'].apply(map_location)
    df['department']  = df['Dept']

    # join 8 skill columns into one comma-separated string for TF-IDF
    skill_cols = [f'skill_{i}' for i in range(1, 9)]
    df['required_skills'] = df[skill_cols].fillna('').apply(
        lambda row: ','.join([s.strip() for s in row if s.strip() != '']),
        axis=1
    )

    # keep only model features + target
    df = df[['job_title', 'location', 'department',
             'experience_years', 'required_skills', 'salary_lpa']].copy()

    # drop salary outliers — bad parses tend to land outside this range
    before = len(df)
    df = df[(df['salary_lpa'] >= 1.5) & (df['salary_lpa'] <= 100.0)]
    print(f'Outlier rows dropped: {before - len(df)}')

    df = df.reset_index(drop=True)
    print(f'Final shape: {df.shape}')
    return df