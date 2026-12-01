from src.models.enums import ReportType
from src.parsing.base_parser import BaseParser
from src.parsing.type_a_parser import TypeAParser
from src.parsing.type_b_parser import TypeBParser
from src.transformation.base_strategy import BaseTransformationStrategy
from src.transformation.type_a_strategy import TypeATransformationStrategy
from src.transformation.type_b_strategy import TypeBTransformationStrategy


class ReportPipelineFactory:
    PARSERS: dict[ReportType, type[BaseParser]] = {
        ReportType.TYPE_A: TypeAParser,
        ReportType.TYPE_B: TypeBParser,
    }

    STRATEGIES: dict[ReportType, type[BaseTransformationStrategy]] = {
        ReportType.TYPE_A: TypeATransformationStrategy,
        ReportType.TYPE_B: TypeBTransformationStrategy,
    }

    @staticmethod
    def get_parser(report_type: ReportType) -> BaseParser:
        try:
            parser_class = ReportPipelineFactory.PARSERS[report_type]
        except KeyError as error:
            raise ValueError(f"סוג דוח לא נתמך בפארסר: {report_type}") from error
        return parser_class()

    @staticmethod
    def get_strategy(report_type: ReportType) -> BaseTransformationStrategy:
        try:
            strategy_class = ReportPipelineFactory.STRATEGIES[report_type]
        except KeyError as error:
            raise ValueError(
                f"סוג דוח לא נתמך באסטרטגיה: {report_type}"
            ) from error
        return strategy_class()