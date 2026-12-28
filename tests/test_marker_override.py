from pytest import ExitCode, Pytester


def test_function_marker_overrides_module_marker(pytester: Pytester) -> None:
    pytester.makepyfile(
        """
        import pytest

        pytestmark = pytest.mark.limit_memory("1MB")

        @pytest.mark.limit_memory("100MB")
        def test_override():
            bytearray(5_000_000)
        """
    )

    assert pytester.runpytest().ret == ExitCode.OK
