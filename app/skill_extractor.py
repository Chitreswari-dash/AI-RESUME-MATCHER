import re
import os

DEFAULT_SKILLS = [
    # Languages
    'python', 'java', 'javascript', 'typescript', 'c++', 'c#', 'ruby', 'go',
    'rust', 'swift', 'kotlin', 'scala', 'r', 'matlab', 'php', 'perl',
    # Web
    'html', 'css', 'react', 'angular', 'vue', 'nodejs', 'express',
    'django', 'flask', 'fastapi', 'spring', 'next.js', 'tailwind',
    # Databases
    'sql', 'mysql', 'postgresql', 'mongodb', 'redis', 'elasticsearch',
    'sqlite', 'cassandra', 'dynamodb', 'oracle', 'neo4j',
    # ML / AI
    'tensorflow', 'pytorch', 'keras', 'scikit-learn', 'scikit learn',
    'pandas', 'numpy', 'matplotlib', 'seaborn', 'xgboost', 'lightgbm',
    'machine learning', 'deep learning', 'natural language processing',
    'nlp', 'computer vision', 'reinforcement learning', 'llm',
    'transformer', 'bert', 'gpt', 'langchain', 'huggingface',
    'neural network', 'convolutional neural network', 'cnn', 'rnn', 'lstm',
    'tfidf', 'tf-idf', 'cosine similarity', 'vectorization', 'tokenization',
    'information retrieval', 'recommendation system', 'feature engineering',
    'classification', 'regression', 'clustering', 'dimensionality reduction',
    # Data
    'data science', 'data analysis', 'data visualization', 'data engineering',
    'etl', 'hadoop', 'spark', 'kafka', 'airflow', 'dbt', 'tableau', 'power bi',
    # Cloud / DevOps
    'aws', 'azure', 'gcp', 'docker', 'kubernetes', 'terraform', 'ansible',
    'linux', 'bash', 'git', 'github', 'gitlab', 'ci/cd', 'jenkins', 'devops',
    # Concepts
    'rest api', 'graphql', 'microservices', 'agile', 'scrum', 'system design',
    'object oriented programming', 'oop', 'data structures', 'algorithms',
    'distributed systems', 'multithreading', 'concurrency', 'design patterns',
]


def load_skills(skills_file_path=None):
    """Load skill list from file, or fall back to the built-in list."""
    if skills_file_path and os.path.exists(skills_file_path):
        with open(skills_file_path, 'r') as f:
            skills = [line.strip().lower() for line in f if line.strip()]
        return skills if skills else DEFAULT_SKILLS
    return DEFAULT_SKILLS


def extract_skills(text, skills_list):
    """Return skills found in text via whole-word regex matching."""
    text_lower = text.lower()
    found = []
    for skill in skills_list:
        pattern = r'\b' + re.escape(skill) + r'\b'
        if re.search(pattern, text_lower):
            found.append(skill)
    return list(set(found))
