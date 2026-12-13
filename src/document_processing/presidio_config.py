# from presidio_analyzer import AnalyzerEngine
# from presidio_analyzer.nlp_engine import NlpEngineProvider


# def create_analyzer() -> AnalyzerEngine:
#     configuration = {
#         "nlp_engine_name": "spacy",
#         "models": [
#             {
#                 "lang_code": "en",
#                 "model_name": "en_core_web_lg",
#             },
#             {
#                 "lang_code": "de",
#                 "model_name": "de_core_news_lg",
#             },
#         ],
#     }

#     provider = NlpEngineProvider(
#         nlp_configuration=configuration
#     )

#     nlp_engine = provider.create_engine()

#     analyzer = AnalyzerEngine(
#         nlp_engine=nlp_engine,
#         supported_languages=["en", "de"],
#     )

#     return analyzer

from presidio_analyzer import AnalyzerEngine
from presidio_analyzer.nlp_engine import NlpEngineProvider

from custom_recognizer import (
    create_invoice_recognizers,
)
from custom_projectrecognizer import create_project_code_recognizers


def create_analyzer() -> AnalyzerEngine:
    configuration = {
        "nlp_engine_name": "spacy",
        "models": [
            {"lang_code": "en", "model_name": "en_core_web_lg"},
            {"lang_code": "de", "model_name": "de_core_news_lg"},
        ],
    }

    provider = NlpEngineProvider(
        nlp_configuration=configuration
    )

    nlp_engine = provider.create_engine()

    analyzer = AnalyzerEngine(
        nlp_engine=nlp_engine,
        supported_languages=["en", "de"],
    )

    for recognizer in create_invoice_recognizers():
        analyzer.registry.add_recognizer(recognizer)
    for recognizer in create_project_code_recognizers():
        analyzer.registry.add_recognizer(recognizer)

    return analyzer