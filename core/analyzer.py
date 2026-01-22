from core.sql import sql_format

# =========================
#  Analyzer
# =========================
class Analyzer():
    def __init__(self):
        pass

    def sql(sql_text: str) -> str:
        return sql_format(sql_text)
