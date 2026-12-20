
from itertools import repeat, starmap

from collections.abc import Callable

from typing import List, Any


def repeat_function(function: Callable[..., Any], times: int | None = None, *args: Any) -> List[Any]:
    """

        repeatedly calls a function, that returns a value, a specified number of times, and returns the results in a list
        based on example provided in itertools documentation: https://docs.python.org/3/library/itertools.html#itertools-recipes

        Parameters
        ----------
        function: Callable[..., Any]
            the function to call
        times: int
            the number of times to call the function
        *args: List[str]
            the parameters to be passed to the function

        Returns
        -------
        List[Any]
            the collected results of calling the function multiple times

    """
    return list(starmap(function, repeat(args, times)) if times else starmap(function, repeat(args)))
