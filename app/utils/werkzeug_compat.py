"""
Compatibility layer for Werkzeug versions.
Provides uniform access to renamed or moved functions across different Werkzeug versions.
"""
import logging

logger = logging.getLogger(__name__)

try:
    # Try to import from werkzeug.urls (older versions)
    from werkzeug.urls import url_quote, url_unquote, url_encode, url_decode
    logger.info("Using werkzeug.urls direct imports")
except ImportError:
    try:
        # Try to import from werkzeug.utils (possible alternate location)
        from werkzeug.utils import url_quote, url_unquote
        from werkzeug.urls import url_encode, url_decode
        logger.info("Using werkzeug mixed imports")
    except ImportError:
        # If both fail, use the newer API (werkzeug >= 2.1.0)
        from urllib.parse import quote as url_quote
        from urllib.parse import unquote as url_unquote
        from werkzeug.urls import url_encode, url_decode
        logger.info("Using urllib.parse fallback for url_quote/url_unquote")

# Export the compatible functions
__all__ = ['url_quote', 'url_unquote', 'url_encode', 'url_decode']
