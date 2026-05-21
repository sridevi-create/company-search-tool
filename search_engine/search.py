from whoosh.qparser import QueryParser

def search(ix, query_str):
    with ix.searcher() as searcher:
        parser = QueryParser("content", ix.schema)
        query = parser.parse(query_str)

        results = searcher.search(query)

        output = []
        for r in results:
            text = r["content"]

            highlighted = text.replace(
                query_str,
                f"<mark>{query_str}</mark>"
            )

            output.append({
                "title": r["title"],
                "score": round(r.score, 3),
                "preview": highlighted[:200],
                "path": r["path"]
            })

        return output