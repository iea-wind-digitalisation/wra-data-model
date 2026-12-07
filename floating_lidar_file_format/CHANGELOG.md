# Changelog - Floating Lidar File Format
All notable changes to this project will be documented in this file. If you make a notable change to the project, please add a line describing the change to the "unreleased" section. The maintainers will make an effort to keep the [Github Releases](https://github.com/iea-wind-digitalisation/wra-data-model/releases) page up to date with this changelog. The format is based on [Semantic Versioning](https://semver.org/) with the YYYY.MM tagged onto the end e.g. '0.1.0-2020.07'

Given a version number MAJOR.MINOR.PATCH, increment the:

    1. MAJOR version when you make incompatible API changes,
    2. MINOR version when you add functionality in a backwards compatible manner, and
    3. PATCH version when you make backwards compatible bug fixes.

Additional labels for pre-release and build metadata are available as extensions to the MAJOR.MINOR.PATCH format.


## [1.1.0-2026.12]
1. To `measurement_station_type` add 
   1. `seabed_frame` (Issue [#294](https://github.com/iea-wind-digitalisation/wra-data-model/issues/294))
   1. `moored` (Issue [#294](https://github.com/iea-wind-digitalisation/wra-data-model/issues/294))

       Note: `adcp` will be removed from this enum in version 2.0.0 release.

1. In `logger_oem`
   1. remove the enum constraint. This allows more flexibility and the below renaming of existing entries without it been a breaking change. (Issue [#293](https://github.com/iea-wind-digitalisation/wra-data-model/issues/293))
   1. add a significant number of additional entries (Issue [#293](https://github.com/iea-wind-digitalisation/wra-data-model/issues/293))
   1. rename `Kintech` to `Kintech Engineering` (Issue [#275](https://github.com/iea-wind-digitalisation/wra-data-model/issues/275))
   1. rename `Ammonit` to `Ammonit Measurement GmbH` (Issue [#292](https://github.com/iea-wind-digitalisation/wra-data-model/issues/292))
   1. remove `Other` from the suggestion list as free-text input now serves this purpose.
1. Update the `$id` to the renamed repository path and correct the file name it referred to. (Issue [#328](https://github.com/iea-wind-digitalisation/wra-data-model/issues/328))

## [1.0.0-2025.06]
- Initial release

