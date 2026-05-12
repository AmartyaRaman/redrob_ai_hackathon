import math

SKILL_ALIASES = { 
  # Languages
  "python": "python",
  "pyhton": "python",
  "java": "java",
  "javascript": "javascript",
  "javascrpit": "javascript",
  "js": "javascript",
  "typescript": "typescript",
  "typescrpit": "typescript",
  "c++": "cpp",
  "cpp": "cpp",
  "r": "r",
  "kotlin": "kotlin",
  # ML / Data
  "machinelearning": "machine_learning",
  "machine learning": "machine_learning",
  "ml": "machine_learning",
  "sklearn": "machine_learning",
  "deeplearning": "deep_learning",
  "deep learning": "deep_learning",
  "deep-learning": "deep_learning",
  "tensorflow": "tensorflow",
  "pytorch": "pytorch",
  "keras": "keras",
  "nlp": "nlp",
  "bert": "bert",
  "xgboost": "xgboost",
  "feature engineering": "feature_engineering",
  "statistics": "statistics",
  "stats": "statistics",
  "regression": "regression",
  "clustering": "clustering",
  "data-viz": "data_visualization",
  "data visualization": "data_visualization",
  "data viz": "data_visualization",
  "matplotlib": "data_visualization",
  "tableau": "data_visualization",
  "power-bi": "data_visualization",
  "power bi": "data_visualization",
  "powerbi": "data_visualization",
  "pandas": "pandas",
  "numpy": "numpy",
  # Web — Frontend
  "react": "react",
  "reacts": "react",
  "reactjs": "react",
  "vue": "vue",
  "vue.js": "vue",
  "vuejs": "vue",
  "redux": "redux",
  "tailwind": "tailwind",
  "html/css": "html_css",
  "html css": "html_css",
  "html": "html_css",
  "css": "html_css",
  "jest": "jest",
  "graphql": "graphql",
  # Web — Backend
  "node.js": "nodejs",
  "nodejs": "nodejs",
  "node js": "nodejs",
  "flask": "flask",
  "spring boot": "spring_boot",
  "springboot": "spring_boot",
  "rest api": "rest_api",
  "rest": "rest_api",
  "restapi": "rest_api",
  "microservices": "microservices",
  # Databases
  "sql": "sql",
  "mysql": "mysql",
  "mysq": "mysql",
  "postgresql": "postgresql",
  "postgres": "postgresql",
  "mongodb": "mongodb",
  "redis": "redis",
  # DevOps / Cloud
  "docker": "docker",
  "kubernetes": "kubernetes",
  "kubernates": "kubernetes",
  "k8s": "kubernetes",
  "ci/cd": "ci_cd",
  "cicd": "ci_cd",
  "ci cd": "ci_cd",
  "aws": "aws",
  # Mobile
  "android": "android",
  "firebase": "firebase",
  # CS Fundamentals
  "algorithms": "algorithms",
  "algoritms": "algorithms",
  "data structure": "data_structures",
  "data structures": "data_structures",
  "competitive programming": "competitive_programming",
  # Design
  "ui/ux": "ui_ux",
  "ui ux": "ui_ux",
  "figma": "figma",
}

resumes = [ 
  { "id": "01", "name": "Arjun Sharma", "skills": "Pyhton, MachineLearning, SQL, pandas, numpy, Deep-learning", "background": "TCS Intern · BITS Pilani CSE 2024" }, { "id": "02", "name": "Priya Nair", "skills": "JavaScrpit, Reacts, Node.JS, MongoDB, REST api, HTML/CSS", "background": "Freelance Web Developer · VIT IT 2024" }, { "id": "03", "name": "Rahul Gupta", "skills": "Java, Spring Boot, MySql, Microservices, Docker, kubernates", "background": "Infosys SDE Intern · IIT Delhi 2023" }, { "id": "04", "name": "Sneha Patel", "skills": "Python, TensorFlow, Keras, NLP, BERT, data-viz, matplotlib", "background": "IISc Research Assistant · IIIT Hyderabad AI 2024" }, { "id": "05", "name": "Vikram Singh", "skills": "C++, Algoritms, Data Structure, competitive programming, python", "background": "Google SWE Intern · IIT Bombay 2024" }, { "id": "06", "name": "Ananya Krishnan", "skills": "javascript, vue.js, python, flask, PostgreSQL, AWS, CI/CD", "background": "Full Stack Developer · NIT Trichy 2022" }, { "id": "07", "name": "Karan Mehta", "skills": "Python, Sklearn, XGboost, feature engineering, SQL, tableau", "background": "Data Analyst · Delhi University 2023" }, { "id": "08", "name": "Deepika Rao", "skills": "Java, Android, Kotlin, Firebase, REST, UI/UX, figma", "background": "Samsung Android Intern · NSIT 2024" }, { "id": "09", "name": "Aditya Kumar", "skills": "Reactjs, TypeScrpit, GraphQL, redux, tailwind, nodejs, jest", "background": "Frontend SDE · Flipkart / IIIT Bangalore" }, { "id": "10", "name": "Meera Iyer", "skills": "python, R, statistics, ML, regression, clustering, Power-BI", "background": "Data Science Intern · Wipro 2024" } 
]

jds = [
   { "JD": "JD-1", "Company": "Kakao (Seoul)", "Role": "ML Engineer", "skills": "Python, Machine Learning, Deep Learning, TensorFlow, PyTorch, SQL, Data Visualization", "Preferred Skills": "NLP, BERT, Feature Engineering, Statistics" }, { "JD": "JD-2", "Company": "Naver (Seongnam)", "Role": "Backend Engineer", "skills": "Java, Spring Boot, MySQL, PostgreSQL, Microservices, Docker, Kubernetes", "Preferred Skills": "REST API, CI/CD, Redis" }, { "JD": "JD-3", "Company": "Line (Seoul)", "Role": "Frontend Engineer", "skills": "JavaScript, React, Vue, TypeScript, REST API, HTML/CSS", "Preferred Skills": "Node.js, GraphQL, Redux, Jest, AWS" } 
]

# compile skills and preferred skills into on key 
for jd in jds:
  skills = jd["skills"] + ", " + jd["Preferred Skills"]
  jd["skills"] = skills


# Reusable function to normalize
def normalize(json_object):
  
  normalized_lists = []
  # Extract the raw skills
  for obj in json_object:
    normalized_list = []

    raw = obj["skills"]
    
    tokens = raw.split(',')

    for token in tokens:
      token = token.strip().lower()

      if token in SKILL_ALIASES:
        token = SKILL_ALIASES[token]
        normalized_list.append(token)
    
    # Deduplication using set
    normalized_lists.append(sorted(set(normalized_list)))

  return normalized_lists


def tf_idf(normalized_skills):
  unique_skills = set()

  for skills in normalized_skills:
    for skill in skills:
      unique_skills.add(skill)

  unique_skills = sorted(unique_skills)

  df = {}

  for skill in unique_skills:

    count = 0

    for resume_skills in normalized_skills:

      if skill in resume_skills:
          count += 1

    df[skill] = count

  idf = {}

  total_resumes = len(normalized_skills)

  for skill in unique_skills:
    idf[skill] = math.log(total_resumes / df[skill])

  resume_vectors = []

  for skills in normalized_skills:
    vector = []

    total_skills = len(skills)
    tf = 1 / total_skills

    for word in unique_skills:
        if word in skills:
          tfidf = tf * idf[word]

          vector.append(tfidf)

        else:
          vector.append(0)

    resume_vectors.append(vector)

  return resume_vectors, unique_skills

def build_jd_vectors(normalized_jd_skills, unique_skills):

  jd_vectors = []

  for skills in normalized_jd_skills:

    vector = []

    for word in unique_skills:

      if word in skills:
        vector.append(1)

      else:
        vector.append(0)

    jd_vectors.append(vector)

  return jd_vectors


def cosine_similarity(vector1, vector2):

  dot_product = 0

  for i in range(len(vector1)):
    dot_product += vector1[i] * vector2[i]

  magnitude1 = 0

  for value in vector1:
    magnitude1 += value * value

  magnitude1 = math.sqrt(magnitude1)

  magnitude2 = 0

  for value in vector2:
    magnitude2 += value * value

  magnitude2 = math.sqrt(magnitude2)

  if magnitude1 == 0 or magnitude2 == 0:
    return 0

  return dot_product / (magnitude1 * magnitude2)


def rank_candidates(resume_vectors, jd_vectors):

  all_rankings = []

  for i in range(len(jd_vectors)):

    current_ranking = []

    for j in range(len(resume_vectors)):

      score = cosine_similarity(
        resume_vectors[j],
        jd_vectors[i]
      )

      current_ranking.append(
        (
          resumes[j]["name"],
          score
        )
      )

    current_ranking.sort(
      key=lambda x: (-x[1], x[0])
    )

    all_rankings.append(current_ranking[:3])

  return all_rankings


normalized_skills = normalize(resumes)
normalized_jd_skills = normalize(jds)


resume_vectors, unique_skills = tf_idf(normalized_skills)

jd_vectors = build_jd_vectors(
  normalized_jd_skills,
  unique_skills
)

rankings = rank_candidates(
  resume_vectors,
  jd_vectors
)

for i in range(len(rankings)):

  print(
    f'{jds[i]["JD"]} — {jds[i]["Company"]} ({jds[i]["Role"]})'
  )

  output = []

  for name, score in rankings[i]:

    output.append(
      f'{name}({round(score, 2):.2f})'
    )

  print(", ".join(output))

  print()
  




    



    
  
  