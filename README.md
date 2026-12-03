# Kerko sample plugin

[KerkoPlugin] is a sample plugin for [Kerko].

Once installed, this plugin will automatically be detected and registered by
Kerko's built-in application upon startup.

Installing:

1. Activate your Python virtual environment.
2. Clone this repository.
3. From the clone's root directory, run `pip install -e .`

Notes:

- For demonstration purposes, this plugin implements all the hooks supported by
  Kerko. Real world plugins will typically implement only a few select hooks.
- Automatic detection is enabled by the entry point defined in `pyproject.toml`.


[Kerko]: https://github.com/whiskyechobravo/kerko
[KerkoPlugin]: https://github.com/whiskyechobravo/kerkoplugin
