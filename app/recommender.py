import pandas as pd


class RecommendationEngine:
    def __init__(self, data_path: str):
        self.df = pd.read_csv(data_path)
        self.df.fillna("", inplace=True)

        # Clean column names
        self.df.columns = self.df.columns.str.strip()

    def recommend(self, job_role, skills, industry, experience_level, top_n=5):
        job_role = job_role.strip().lower()
        industry = industry.strip().lower()
        experience_level = experience_level.strip().lower()
        skills = [s.strip().lower() for s in skills]

        results = []

        for idx, row in self.df.iterrows():
            score = 0.0

            row_role = str(row["job_role"]).strip().lower()
            row_industry = str(row["industry"]).strip().lower()
            row_exp = str(row["experience_level"]).strip().lower()
            row_skills = str(row["skills"]).strip().lower()

            if job_role == row_role:
                score += 0.5

            if industry == row_industry:
                score += 0.3

            if experience_level == row_exp:
                score += 0.2

            for skill in skills:
                if skill in row_skills:
                    score += 0.1

            results.append((idx, score))

        results.sort(key=lambda x: x[1], reverse=True)

        recommendations = []

        for idx, score in results[:top_n]:
            recommendations.append({
                "assessment_id": int(self.df.iloc[idx]["assessment_id"]),
                "assessment_name": self.df.iloc[idx]["assessment_name"],
                "assessment_type": self.df.iloc[idx]["assessment_type"],
                "duration_minutes": int(self.df.iloc[idx]["duration_minutes"]),
                "remote_support": self.df.iloc[idx]["remote_support"],
                "similarity_score": round(score, 3)
            })

        return recommendations