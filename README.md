# Fedora Package: epson-inkjet-printer-escpr

This repository contains the packaging files for `epson-inkjet-printer-escpr`, unretired and fixed for modern Fedora.

## Why was this package retired?

The package was previously orphaned and eventually retired. Because it lacked an active maintainer, it was never patched to keep up with modern compilers. As a result, the upstream 1.8.10 source code fails to build on current Fedora versions with GCC 15 due to fatal -Wimplicit-function-declaration errors. This repository unretires the package and provides the necessary fixes to make it build and work again.

## What does the patch fix?

The patch (`fix-gcc15-build-failures.patch`) addresses the following:

1. Exposes missing API function prototypes (`SetupJobAttrib`, `SendStartJob`) in `epson-escpr-api.h`.
2. Updates `filter.c` to use the new `eps*` function names (e.g., `epsStartJob`, `epsPrintBand`) that upstream renamed but forgot to update in the CUPS filter wrapper.

## Testing

- **Hardware:** Tested successfully on a physical Epson L3150 printer.
- **OS:** Fedora 44 (Rawhide).
- **Build:** `rpmbuild -ba` succeeds, and the driver reads the hardware successfully.
- **rpmlint:** 1 error (incorrect-fsf-address, intentionally left verbatim), 2 warnings (invalid-url, ignored).

## Package Review

- Bugzilla: <https://bugzilla.redhat.com/show_bug.cgi?id=2586057>
- Sponsorship: <https://forge.fedoraproject.org/packaging/sponsors/issues/821>
