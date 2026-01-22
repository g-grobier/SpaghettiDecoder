import sqlparse


def sql_format(sql_text: str) -> str:
    result = ""
    sql_text_formated = _sql_format(sql_text)
    array_origin = sql_text.splitlines()
    array_formated = sql_text_formated.splitlines()
    index = 0
    len_array_origin = len(array_origin)
    for line in array_formated:
        if line.strip() == "":
            continue
        lineX = line.strip().replace(" ", "")
        array_origin[index] = array_origin[index].replace(" ", "")
        while lineX not in array_origin[index]:
            if (index + 1) >= len_array_origin:
                break
            index += 1
            array_origin[index] = array_origin[index].replace(" ", "")
        result +=  line + "\t{"+str(index+1)+"}\n"
        array_origin[index] = array_origin[index].removeprefix(lineX)
    return result

def _sql_format(sql_text: str) -> str:
    return sqlparse.format(
        sql_text,
        reindent=True,
        keyword_case=None,          # NO toca SELECT / select
        identifier_case=None,       # NO toca nombres de tablas/columnas
        strip_comments=False,       # conserva comentarios
        use_space_around_operators=True,
    )

