from typing import Any

from app.tools.tool_registry import business_tool_registry


class BusinessCapabilityService:
    def get_available_capabilities(self) -> dict[str, Any]:
        return {
            "domains": self._get_domains(),
            "tools": self._get_tools(),
        }

    def _get_domains(self) -> list[dict[str, str]]:
        return [
            {
                "name": domain.value,
                "label": domain.value.capitalize(),
            }
            for domain in business_tool_registry.list_domains()
        ]

    def _get_tools(self) -> list[dict[str, Any]]:
        capabilities = []

        for tool in business_tool_registry.list_all_tools():
            capabilities.append(
                {
                    "domain": tool.domain.value,
                    "tool_name": tool.tool_name,
                    "description": tool.description,
                    "parameters": [parameter.model_dump() for parameter in tool.parameters],
                }
            )

        return capabilities
