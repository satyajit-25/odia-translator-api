from deep_translator import GoogleTranslator


class TranslatorService:

    @staticmethod
    def translate_to_odia(text: str) -> str:
        try:
            translated = GoogleTranslator(
                source="en",
                target="or"
            ).translate(text)

            return translated

        except Exception as e:
            return f"Translation Error : {str(e)}"