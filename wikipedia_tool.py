import wikipedia


def wikipedia_search(query):

    try:

        wikipedia.set_lang("en")

        result = wikipedia.summary(
            query,
            sentences=4,
            auto_suggest=True
        )

        return result

    except wikipedia.DisambiguationError as e:

        return (
            "Multiple results found.\n\n"
            + ", ".join(e.options[:5])
        )

    except wikipedia.PageError:

        return "No Wikipedia page found."

    except Exception as e:

        return str(e)