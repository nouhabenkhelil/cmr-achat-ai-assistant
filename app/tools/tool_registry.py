from app.schemas.business_tool_schema import BusinessDomain, ToolDefinition
from app.tools.production.catalog import PRODUCTION_TOOL_DEFINITIONS
from app.tools.purchase.catalog import PURCHASE_TOOL_DEFINITIONS
from app.tools.sales.catalog import SALES_TOOL_DEFINITIONS
from app.tools.stock.catalog import STOCK_TOOL_DEFINITIONS


class BusinessToolRegistry:
    def __init__(self) -> None:
        self._tools_by_domain: dict[
            BusinessDomain,
            dict[str, ToolDefinition],
        ] = {}

    def register_tool(self, tool: ToolDefinition) -> None:
        domain_tools = self._tools_by_domain.setdefault(tool.domain, {})
        domain_tools[tool.tool_name] = tool

    def register_tools(self, tools: list[ToolDefinition]) -> None:
        for tool in tools:
            self.register_tool(tool)

    def get_tools(
        self,
        domain: BusinessDomain | str,
    ) -> list[ToolDefinition]:
        normalized_domain = self._normalize_domain(domain)
        return list(
            self._tools_by_domain.get(
                normalized_domain,
                {},
            ).values()
        )

    def get_tool(
        self,
        domain: BusinessDomain | str,
        tool_name: str,
    ) -> ToolDefinition | None:
        normalized_domain = self._normalize_domain(domain)
        return self._tools_by_domain.get(
            normalized_domain,
            {},
        ).get(tool_name)

    def list_all_tools(self) -> list[ToolDefinition]:
        tools: list[ToolDefinition] = []

        for domain in BusinessDomain:
            tools.extend(
                self._tools_by_domain.get(
                    domain,
                    {},
                ).values()
            )

        return tools

    def list_domains(self) -> list[BusinessDomain]:
        return [
            domain
            for domain in BusinessDomain
            if domain in self._tools_by_domain
        ]

    @staticmethod
    def _normalize_domain(
        domain: BusinessDomain | str,
    ) -> BusinessDomain:
        if isinstance(domain, BusinessDomain):
            return domain
        return BusinessDomain(domain)


def build_business_tool_registry() -> BusinessToolRegistry:
    registry = BusinessToolRegistry()

    registry.register_tools(PURCHASE_TOOL_DEFINITIONS)
    registry.register_tools(SALES_TOOL_DEFINITIONS)
    registry.register_tools(STOCK_TOOL_DEFINITIONS)
    registry.register_tools(PRODUCTION_TOOL_DEFINITIONS)

    return registry


business_tool_registry = build_business_tool_registry()