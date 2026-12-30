Workarounds for successful unit testing

**Symptom:** Running `pytest` or importing `BootEvent` failed to locate the `pxe_controller` package
**Cause:** The project uses a `src/` layout, packages we not installed in active environment
**Solution:** Types found in `pyproject.toml` `[tool.setuptools.packages.find]' and ran `pip install -e .` from project root
**Verification:** `pytest` discovered the module and ran the test cleanly
