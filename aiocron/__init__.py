# -*- coding: utf-8 -*-
from cronsim import CronSim
from datetime import datetime
from functools import wraps, partial
from tzlocal import get_localzone
from uuid import uuid4
import time
import asyncio
import sys
import inspect




def wrap_func(func):
    """wrap in a coroutine"""
    pass


class Cron(object):
    def __init__(
        self,
        spec,
        func=None,
        args=(),
        kwargs=None,
        start=False,
        uuid=None,
        loop=None,
        tz=None,
    ):
        self.spec = spec
        if func is not None:
            kwargs = kwargs or {}
            self.func = func if not (args or kwargs) else partial(func, *args, **kwargs)
        else:
            self.func = null_callback
        self.tz = get_localzone() if tz is None else tz
        self.cron = wrap_func(self.func)
        self.auto_start = start
        self.uuid = uuid if uuid is not None else uuid4()
        self.handle = self.future = self.cronsim = None
        self.loop = loop if loop is not None else asyncio.get_event_loop()
        if start and self.func is not null_callback:
            self.handle = self.loop.call_soon_threadsafe(self.start)

    def start(self):
        """Start scheduling"""
        pass

    def stop(self):
        """Stop scheduling"""
        pass

    async def next(self, *args):
        """yield from .next()"""
        pass

    def initialize(self):
        """Initialize cronsim and related times"""
        pass

    def get_next(self):
        """Return next iteration time related to loop time"""
        pass

    def call_next(self):
        """Set next hop in the loop. Call task"""
        pass

    def call_func(self, *args, **kwargs):
        """Called. Take care of exceptions using gather"""
        pass

    def set_result(self, result):
        """Set future's result if needed (can be an exception).
        Else raise if needed."""
        pass

    def __call__(self, func):
        """Used as a decorator"""
        self.func = func
        self.cron = wrap_func(func)
        if self.auto_start:
            self.loop.call_soon_threadsafe(self.start)
        return self

    def __str__(self):
        return "{0.spec} {0.func}".format(self)

    def __repr__(self):
        return "<Cron {0.spec} {0.func}>".format(self)


