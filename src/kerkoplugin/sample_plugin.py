import logging

from flask import Flask

from kerko.criteria import Criteria
from kerko.hooks import Any, hookimpl

logger = logging.getLogger(__name__)


class SamplePlugin:
    """A sample plugin for Kerko."""

    # App hooks.

    @hookimpl
    def init_app(self, app: Flask) -> None:  # noqa: ARG002
        logger.debug("init_app hook called")

    # Cache hooks.

    @hookimpl
    def extra_zotero_locale(self) -> list[str]:
        logger.debug("extra_zotero_locale hook called")
        return []

    @hookimpl
    def extra_zotero_csl_styles(self) -> list[str]:
        logger.debug("extra_zotero_csl_styles hook called")
        return []

    @hookimpl
    def extra_zotero_export_formats(self) -> list[str]:
        logger.debug("extra_zotero_export_formats hook called")
        return []

    # Search hooks.

    @hookimpl
    def extra_search_result_fields(self) -> list[str]:
        logger.debug("extra_search_result_fields hook called")
        return []

    # View hooks.

    @hookimpl
    def search_single_alter_context(self, criteria: Criteria, context: dict[str, Any]) -> None:  # noqa: ARG002
        logger.debug("search_single_alter_context hook called")

    @hookimpl
    def search_list_alter_context(self, criteria: Criteria, context: dict[str, Any]) -> None:  # noqa: ARG002
        logger.debug("search_list_alter_context hook called")

    @hookimpl
    def search_empty_alter_context(self, criteria: Criteria, context: dict[str, Any]) -> None:  # noqa: ARG002
        logger.debug("search_empty_alter_context hook called")

    @hookimpl
    def atom_feed_alter_context(self, criteria: Criteria, context: dict[str, Any]) -> None:  # noqa: ARG002
        logger.debug("atom_feed_alter_context hook called")

    @hookimpl
    def item_view_alter_context(self, item: dict[str, Any], context: dict[str, Any]) -> None:  # noqa: ARG002
        logger.debug("item_view_alter_context hook called")

    @hookimpl
    def page_alter_context(self, item: dict[str, Any], context: dict[str, Any]) -> None:  # noqa: ARG002
        logger.debug("page_alter_context hook called")
