# -*- coding: utf-8 -*-
"""Init and utils."""
from zope.i18nmessageid import MessageFactory
from zope.interface import directlyProvidedBy
from zope.interface import directlyProvides


_ = MessageFactory("collective.exportimport")


def mark_request(request, iface):
    """Mark the request with iface, before the browser layers it provides.

    alsoProvides would add iface after the browser layers that
    plone.browserlayer has already set on the request: then a serializer or
    deserializer that an add-on registers for its own browser layer would win
    over the one we register for iface.
    """
    directlyProvides(request, iface, directlyProvidedBy(request) - iface)
