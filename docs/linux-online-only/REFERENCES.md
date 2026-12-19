# References and limits

**Planning baseline.** The source links were carried forward from the design brief dated 18 December 2026. Its snapshot was `bec47899c128a087abfa561692d3dc565e95da4b`. This is a historical reference for a design discussion. The implementation base remains unselected.

The brief identified a Linux 4.1.1.1 development version, a Linux Qt/QML frontend, and Windows and macOS virtual-file paths. It also noted that the Linux configuration selected Off and that the extension server was gated by platform. These observations need verification against the later chosen base. Do not equate development metadata with the installed stable version.

## Project and platform references

- [Reference snapshot](https://github.com/Infomaniak/desktop-kDrive/commit/bec47899c128a087abfa561692d3dc565e95da4b)
- [kDrive online and offline storage · FAQ 535](https://www.infomaniak.com/de/support/faq/535/kdrive-app-version-4-desktop-verwalten-sie-die-synchronisierungs-und-speichereinstellungen-fur-dateien-sowohl-online-als-auch-offline)
- [Desktop project and contribution policy](https://github.com/Infomaniak/desktop-kDrive)
- [Windows Cloud Files API](https://learn.microsoft.com/en-us/windows/win32/cfapi/build-a-cloud-file-sync-engine)
- [Linux kernel FUSE](https://www.kernel.org/doc/html/latest/filesystems/fuse/fuse.html)
- [Project guidance](https://github.com/Infomaniak/desktop-kDrive/blob/bec47899c128a087abfa561692d3dc565e95da4b/AGENTS.md)
- [Server guidance](https://github.com/Infomaniak/desktop-kDrive/blob/bec47899c128a087abfa561692d3dc565e95da4b/src/server/AGENTS.md)
- [VFS contract](https://github.com/Infomaniak/desktop-kDrive/blob/bec47899c128a087abfa561692d3dc565e95da4b/src/libcommonserver/vfs/vfs.h)
- [Shell extensions](https://github.com/Infomaniak/desktop-kDrive/blob/bec47899c128a087abfa561692d3dc565e95da4b/extensions/AGENTS.md)
- [Cinnamon developer guide](https://github.com/linuxmint/doc-developer-guide/blob/master/docs/cinnamon.rst)
- [Nemo](https://github.com/linuxmint/nemo)
- [Nemo extensions](https://github.com/linuxmint/nemo-extensions)
- [Sync engine](https://github.com/Infomaniak/desktop-kDrive/blob/bec47899c128a087abfa561692d3dc565e95da4b/src/libsyncengine/AGENTS.md)
- [Test guidance](https://github.com/Infomaniak/desktop-kDrive/blob/bec47899c128a087abfa561692d3dc565e95da4b/test/AGENTS.md)
- [Linux build notes](https://github.com/Infomaniak/desktop-kDrive/blob/bec47899c128a087abfa561692d3dc565e95da4b/infomaniak-build-tools/linux/Readme.md)
- [Linux installation · FAQ 617](https://www.infomaniak.com/en/support/faq/617/install-kdrive-on-linux)
- [libfuse operations](https://libfuse.github.io/doxygen/structfuse__operations.html)
- [Platform versions](https://github.com/Infomaniak/desktop-kDrive/blob/bec47899c128a087abfa561692d3dc565e95da4b/version.json)
- [Linux Qt and QML guidance](https://github.com/Infomaniak/desktop-kDrive/blob/bec47899c128a087abfa561692d3dc565e95da4b/src/gui4/linux/AGENTS.md)
- [Virtual file modes](https://github.com/Infomaniak/desktop-kDrive/blob/bec47899c128a087abfa561692d3dc565e95da4b/src/libcommon/utility/cstypes.h#L328-L333)
- [Mode selection for new roots](https://github.com/Infomaniak/desktop-kDrive/blob/bec47899c128a087abfa561692d3dc565e95da4b/src/server/requests/serverrequests.cpp#L770-L778)
- [Provider selection](https://github.com/Infomaniak/desktop-kDrive/blob/bec47899c128a087abfa561692d3dc565e95da4b/src/libcommonserver/vfs/vfs.cpp#L327-L341)
- [Extension server startup](https://github.com/Infomaniak/desktop-kDrive/blob/bec47899c128a087abfa561692d3dc565e95da4b/src/server/comm/commmanager.cpp#L112-L137)
- [Extension server creation](https://github.com/Infomaniak/desktop-kDrive/blob/bec47899c128a087abfa561692d3dc565e95da4b/src/server/comm/commmanager.cpp#L64-L72)

## Documentation and measurement methods

- [arc42 architecture sections](https://docs.arc42.org/home/) inform the structure of the architecture chapter.
- [C4 diagrams](https://c4model.com/diagrams) inform the context, container and component views. The graphics here are specific to this proposal.
- [Linux proc filesystem](https://docs.kernel.org/filesystems/proc.html) describes process counters and aggregate memory accounting.
- [Linux process memory maps](https://man7.org/linux/man-pages/man5/proc_pid_smaps.5.html) explain PSS.
- [Linux process statistics](https://man7.org/linux/man-pages/man5/proc_pid_stat.5.html) define user and kernel CPU ticks.

These links provide context. Performance budgets, test priorities, operation names, diagrams and deployment options are proposal-specific. None of the linked projects has approved them. Links to external sites are optional when reading the offline edition.
