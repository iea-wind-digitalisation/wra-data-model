# Changelog
All notable changes to this project will be documented in this file. If you make a notable change to the project, please add a line describing the change to the "unreleased" section. The maintainers will make an effort to keep the [Github Releases](https://github.com/iea-wind-digitalisation/wra-data-model/releases) page up to date with this changelog. The format is based on [Semantic Versioning](https://semver.org/) with the YYYY.MM tagged onto the end e.g. '0.1.0-2020.07'

Given a version number MAJOR.MINOR.PATCH, increment the:

    1. MAJOR version when you make incompatible API changes,
    2. MINOR version when you add functionality in a backwards compatible manner, and
    3. PATCH version when you make backwards compatible bug fixes.

Additional labels for pre-release and build metadata are available as extensions to the MAJOR.MINOR.PATCH format.

## [2.0.0-202X.XX]


## [1.5.0-2026.12]
1. To `measurement_station_type` add 
   1. `seabed_frame` (Issue [#294](https://github.com/iea-wind-digitalisation/wra-data-model/issues/294))
   1. `moored` (Issue [#294](https://github.com/iea-wind-digitalisation/wra-data-model/issues/294))

       Note: `adcp` will be removed from this enum in version 2.0.0 release.

1. To `statistic_type` add 
   1. `value` (Issue [#295](https://github.com/iea-wind-digitalisation/wra-data-model/issues/295))
1. To `measurement_type` add 
   1. `speed_of_sound_in_air` (Issue [#296](https://github.com/iea-wind-digitalisation/wra-data-model/issues/296))
   1. `speed_of_sound_in_water` (Issue [#296](https://github.com/iea-wind-digitalisation/wra-data-model/issues/296))
   1. `water_pressure` (Issue [#296](https://github.com/iea-wind-digitalisation/wra-data-model/issues/296))
   1. `specific_conductivity` (Issue [#296](https://github.com/iea-wind-digitalisation/wra-data-model/issues/296))
   1. `density_anomaly` (Issue [#296](https://github.com/iea-wind-digitalisation/wra-data-model/issues/296))
   1. `dew_point_temperature` (Issue [#304](https://github.com/iea-wind-digitalisation/wra-data-model/issues/304))
   1. `row_checksum` (Issue [#305](https://github.com/iea-wind-digitalisation/wra-data-model/issues/305))
   1. `leaf_surface_wetness` (Issue [#274](https://github.com/iea-wind-digitalisation/wra-data-model/issues/274))
   1. `reflected_irradiance` (Issue [#270](https://github.com/iea-wind-digitalisation/wra-data-model/issues/270))
   1. `upflow_angle` (Issue [#290](https://github.com/iea-wind-digitalisation/wra-data-model/issues/290))
1. To `sensor_type` add
   1. `leaf_wetness_sensor` (Issue [#274](https://github.com/iea-wind-digitalisation/wra-data-model/issues/274))
1. To `measurement_units` add 
   1. `mS/cm` (Issue [#296](https://github.com/iea-wind-digitalisation/wra-data-model/issues/296))
   1. `μS/cm` (Issue [#296](https://github.com/iea-wind-digitalisation/wra-data-model/issues/296))
   1. `mL` (Issue [#306](https://github.com/iea-wind-digitalisation/wra-data-model/issues/306))
1. In `logger_oem`
   1. remove the enum constraint. This allows more flexibility and the below renaming of existing entries without it been a breaking change. (Issue [#293](https://github.com/iea-wind-digitalisation/wra-data-model/issues/293))
   1. add a significant number of additional entries (Issue [#293](https://github.com/iea-wind-digitalisation/wra-data-model/issues/293))
   1. rename `Kintech` to `Kintech Engineering` (Issue [#275](https://github.com/iea-wind-digitalisation/wra-data-model/issues/275))
   1. rename `Ammonit` to `Ammonit Measurement GmbH` (Issue [#292](https://github.com/iea-wind-digitalisation/wra-data-model/issues/292))
   1. remove `Other` from the suggestion list as free-text input now serves this purpose.
1. To `logger_measurement_config` add
   1. `digital_protocol_type` (Issue [#307](https://github.com/iea-wind-digitalisation/wra-data-model/issues/307))
   1. `digital_com_port` (Issue [#307](https://github.com/iea-wind-digitalisation/wra-data-model/issues/307))
   1. `digital_bus_channel` (Issue [#307](https://github.com/iea-wind-digitalisation/wra-data-model/issues/307))
   1. `digital_baud_rate` (Issue [#307](https://github.com/iea-wind-digitalisation/wra-data-model/issues/307))
1. In `model_config`
   1. remove the enum constraint from `reanalysis`, allowing any string or null. The existing enum values are retained as suggested values. `Other` has been removed as free-text input now serves this purpose. (Issue [#318](https://github.com/iea-wind-digitalisation/wra-data-model/issues/318))
   1. declare `"type": "string"` on the `reanalysis` enum branch. Validation is unchanged, as every value in the branch is already a string, but the declaration lets the [Pydantic data model](tools/pydantic_model) generate `Reanalysis` as a `StrEnum` rather than a plain `Enum`. (Issue [#336](https://github.com/iea-wind-digitalisation/wra-data-model/issues/336))
1. Add a [Pydantic data model](tools/pydantic_model), a Python implementation of the _WRA Data Model_ generated from the JSON Schema, for validating and parsing data files in Python. Note: this has no impact on the JSON Schema. (PR [#281](https://github.com/iea-wind-digitalisation/wra-data-model/pull/281))
1. In the [Pydantic data model](tools/pydantic_model), nullable enumerations are now generated as `StrEnum` rather than a plain `Enum`, so a member behaves as its string value. Note: this has no impact on the JSON Schema. (Issue [#331](https://github.com/iea-wind-digitalisation/wra-data-model/issues/331))
1. Update the repository URLs and naming following the rename of the organisation to `iea-wind-digitalisation` and the repository to `wra-data-model`. This includes the schema `$id` and the image link in the `number_of_repetitive_patterns_on_face` description. (Issue [#328](https://github.com/iea-wind-digitalisation/wra-data-model/issues/328))
1. Fix the Form App, which rendered blank after the rename because the build encoded the old GitHub Pages path. Note: this has no impact on the JSON Schema. (Issue [#328](https://github.com/iea-wind-digitalisation/wra-data-model/issues/328))


## [1.4.0-2025.06]
1. Introduce the first release of the [Floating Lidar File Format](https://github.com/iea-wind-digitalisation/wra-data-model/tree/master/floating_lidar_file_format) developed based on discussion [#268](https://github.com/iea-wind-digitalisation/wra-data-model/discussions/268).
1. To `lidar_config` add:
   1. `logger_stated_device_datum_plane_height_m` (Issue [#254](https://github.com/iea-wind-digitalisation/wra-data-model/issues/254))
   1. `logger_stated_device_orientation_deg` (Issue [#254](https://github.com/iea-wind-digitalisation/wra-data-model/issues/254))
1. To `calibration` add:
   1. `slope_unit` (Issue [#248](https://github.com/iea-wind-digitalisation/wra-data-model/issues/248))
   1. `offset_unit` (Issue [#248](https://github.com/iea-wind-digitalisation/wra-data-model/issues/248))
   1. `sensitivity_unit` (Issue [#248](https://github.com/iea-wind-digitalisation/wra-data-model/issues/248))
1. As a result of Issue [#248](https://github.com/iea-wind-digitalisation/wra-data-model/issues/248) above, `measurement_units` are now a definition.
1. To `measurement_units` enum add:
   1. `mV` (Issue [#260](https://github.com/iea-wind-digitalisation/wra-data-model/issues/260))
   1. `(m/s)/mV` (Issue [#260](https://github.com/iea-wind-digitalisation/wra-data-model/issues/260))
   1. `mbar/V` (Issue [#260](https://github.com/iea-wind-digitalisation/wra-data-model/issues/260))
   1. `mbar/mV` (Issue [#260](https://github.com/iea-wind-digitalisation/wra-data-model/issues/260))
   1. `hPa/V` (Issue [#260](https://github.com/iea-wind-digitalisation/wra-data-model/issues/260))
   1. `hPa/mV` (Issue [#260](https://github.com/iea-wind-digitalisation/wra-data-model/issues/260))
   1. `deg_C/V` (Issue [#260](https://github.com/iea-wind-digitalisation/wra-data-model/issues/260))
   1. `deg_C/mV` (Issue [#260](https://github.com/iea-wind-digitalisation/wra-data-model/issues/260))
   1. `%/V` (Issue [#260](https://github.com/iea-wind-digitalisation/wra-data-model/issues/260))
   1. `%/mV` (Issue [#260](https://github.com/iea-wind-digitalisation/wra-data-model/issues/260))
   1. `m^2/Hz` (Discussion [#268](https://github.com/iea-wind-digitalisation/wra-data-model/discussions/268#discussioncomment-13236974))
   1. `m^2_s` (Discussion [#268](https://github.com/iea-wind-digitalisation/wra-data-model/discussions/268#discussioncomment-13382090))
   1. `Pa` (Issue [#279](https://github.com/iea-wind-digitalisation/wra-data-model/issues/279))
   1. `ppm` (Discussion [#268](https://github.com/iea-wind-digitalisation/wra-data-model/discussions/268#discussioncomment-13450779))
   1. `ug/L` (Discussion [#268](https://github.com/iea-wind-digitalisation/wra-data-model/discussions/268#discussioncomment-13450779))
   1. `ntu`, `fnu` and `ftu` (Discussion [#268](https://github.com/iea-wind-digitalisation/wra-data-model/discussions/268#discussioncomment-13450779))
1. To `sensor_type` add:
   1. `calc` (Discussion [#268](https://github.com/iea-wind-digitalisation/wra-data-model/discussions/268#discussioncomment-11257819))
   1. `fuel_gauge` (Discussion [#268](https://github.com/iea-wind-digitalisation/wra-data-model/discussions/268#discussioncomment-11257819))
   1. `microwave_temperature_profiler` (Discussion [#268](https://github.com/iea-wind-digitalisation/wra-data-model/discussions/268#discussioncomment-12266281))
   1. `nephelometer` (Discussion [#268](https://github.com/iea-wind-digitalisation/wra-data-model/discussions/268#discussioncomment-12266281))
   1. `wave_buoy` (Discussion [#268](https://github.com/iea-wind-digitalisation/wra-data-model/discussions/268#discussioncomment-12716402))
   1. `transmissometer` (Discussion [#268](https://github.com/iea-wind-digitalisation/wra-data-model/discussions/268#discussioncomment-12266281))
   1. `fluorometer` (Discussion [#268](https://github.com/iea-wind-digitalisation/wra-data-model/discussions/268#discussioncomment-13450779))
   1. `gps_motion_unit` (Discussion [#268](https://github.com/iea-wind-digitalisation/wra-data-model/discussions/268#discussioncomment-13450779))
1. To `measurement_type` add:
   1. `fuel_level` (Discussion [#268](https://github.com/iea-wind-digitalisation/wra-data-model/discussions/268#discussioncomment-11257819))
   1. `pitch` (Discussion [#268](https://github.com/iea-wind-digitalisation/wra-data-model/discussions/268#discussioncomment-12266281))
   1. `roll` (Discussion [#268](https://github.com/iea-wind-digitalisation/wra-data-model/discussions/268#discussioncomment-12266281))
   1. `heading` (Discussion [#268](https://github.com/iea-wind-digitalisation/wra-data-model/discussions/268#discussioncomment-12266281))
   1. `turbidity` (Discussion [#268](https://github.com/iea-wind-digitalisation/wra-data-model/discussions/268#discussioncomment-12266281))
   1. `visibility_in_air` (Discussion [#268](https://github.com/iea-wind-digitalisation/wra-data-model/discussions/268#discussioncomment-12266281))
   1. `wave_energy_spectrum` (Discussion [#268](https://github.com/iea-wind-digitalisation/wra-data-model/discussions/268#discussioncomment-13236974))
   1. `wave_energy_spectrum_maximum` (Discussion [#268](https://github.com/iea-wind-digitalisation/wra-data-model/discussions/268#discussioncomment-13236974))
   1. `wave_period_first_frequency` (Discussion [#268](https://github.com/iea-wind-digitalisation/wra-data-model/discussions/268#discussioncomment-13236974))
   1. `wave_period_second_frequency` (Discussion [#268](https://github.com/iea-wind-digitalisation/wra-data-model/discussions/268#discussioncomment-13236974))
   1. `wave_period_zero_crossing` (Discussion [#268](https://github.com/iea-wind-digitalisation/wra-data-model/discussions/268#discussioncomment-13236974))
   1. `mass_concentration` (Discussion [#268](https://github.com/iea-wind-digitalisation/wra-data-model/discussions/268#discussioncomment-13450779))
1. Bug fixes:
   1. Add `null` to `license` type as it is optional (Issue [#269](https://github.com/iea-wind-digitalisation/wra-data-model/issues/269))


## [1.3.0-2024.03]

1. Adding a new table to capture details of modelled VMM and reanalysis datasets (Issue [#214](https://github.com/iea-wind-digitalisation/wra-data-model/issues/214))
   1. This is called `model_config` which is at the same level as `logger_main_config` and contains similar information.
   1. Resulting duplicate properties `offset_from_utc_hrs`, `averaging_period_minutes` and `timestamp_is_end_of_period` were moved to Definitions.
   1. `reanalysis` and `virtual_met_mast` enums were added to `measurement_station_type` as outlined below.
1. To `measurement_type` enum add:
   1. `obukhov_length` (Issue [#182](https://github.com/iea-wind-digitalisation/wra-data-model/issues/182))
1. To `statistic_type_id` enum add:
   1. `ti30sec` (Issue [#218](https://github.com/iea-wind-digitalisation/wra-data-model/issues/218))
1. To `measurement_units_id` enum add:
   1. `cm/s` (Issue [#241](https://github.com/iea-wind-digitalisation/wra-data-model/issues/241))
   1. `mm/s` (Issue [#241](https://github.com/iea-wind-digitalisation/wra-data-model/issues/241))
1. To `measurement_station_type` enum add:
   1. `wave_buoy` (Issue [#226](https://github.com/iea-wind-digitalisation/wra-data-model/issues/226))
   1. `adcp` (Issue [#226](https://github.com/iea-wind-digitalisation/wra-data-model/issues/226))
   1. `virtual_met_mast` (Issue [#214](https://github.com/iea-wind-digitalisation/wra-data-model/issues/214))
   1. `reanalysis` (Issue [#214](https://github.com/iea-wind-digitalisation/wra-data-model/issues/214))
1. To `sensor_type` enum add:
   1. `altimeter` (Issue [#226](https://github.com/iea-wind-digitalisation/wra-data-model/issues/226))
   1. `PTH` (Issue [#247](https://github.com/iea-wind-digitalisation/wra-data-model/issues/247))
1. To `measurement_location` add:
   1. `uuid` (Issue [#232](https://github.com/iea-wind-digitalisation/wra-data-model/issues/232))
1. At top level, add `license` (Issue [#225](https://github.com/iea-wind-digitalisation/wra-data-model/issues/225))
1. Bug fixes:
   1. Add `null` to `height_reference` enum to match its type (Issue [#215](https://github.com/iea-wind-digitalisation/wra-data-model/issues/215))
   1. In `plant_type` enum, remove double quotes around the `null` (Issue [#217](https://github.com/iea-wind-digitalisation/wra-data-model/issues/217)).


## [1.2.0-2023.01]

The majority of the changes in this release are to expand the data model to include floating lidar sensors, measurement 
types and units.

1. To `sensor` object, added:
    1. `sensor_body_size_mm` (Issue [#155](https://github.com/iea-wind-digitalisation/wra-data-model/issues/155))
1. Fix inconsistency with data types for:
   1. `logger_firmware_version` (Issue [#87](https://github.com/iea-wind-digitalisation/wra-data-model/issues/87))
   1. `measurement_units_id` (Issue [#193](https://github.com/iea-wind-digitalisation/wra-data-model/issues/193))
   1. `mast_geometry_id` (Issue [#193](https://github.com/iea-wind-digitalisation/wra-data-model/issues/193))
   1. `classification` (Issue [#193](https://github.com/iea-wind-digitalisation/wra-data-model/issues/193))
   1. `structure_type_id` (Issue [#193](https://github.com/iea-wind-digitalisation/wra-data-model/issues/193))
   1. `orientation_reference` (Issue [#193](https://github.com/iea-wind-digitalisation/wra-data-model/issues/193))
   1. `device_vertical_orientation` (Issue [#193](https://github.com/iea-wind-digitalisation/wra-data-model/issues/193))
   1. `sensor_type_id` (Issue [#193](https://github.com/iea-wind-digitalisation/wra-data-model/issues/193))
   1. `mounting_type_id` (Issue [#193](https://github.com/iea-wind-digitalisation/wra-data-model/issues/193))
   1. `mast_properties`.`date_from` (Issue [#193](https://github.com/iea-wind-digitalisation/wra-data-model/issues/193))
   1. `lidar_config`.`date_from` (Issue [#193](https://github.com/iea-wind-digitalisation/wra-data-model/issues/193))
   1. `vertical_profiler_properties`.`date_from` (Issue [#193](https://github.com/iea-wind-digitalisation/wra-data-model/issues/193))
   1. `height_reference` (Issue [#202](https://github.com/iea-wind-digitalisation/wra-data-model/issues/202))
1. To `logger_measurement_config` object:
    1. added `logger_stated_boom_orientation_deg` (Issue [#190](https://github.com/iea-wind-digitalisation/wra-data-model/issues/190))
1. To `sensor_type` enum add:
   1. `lidar` (Issue [#186](https://github.com/iea-wind-digitalisation/wra-data-model/issues/186)),
   2. `sodar` (Issue [#186](https://github.com/iea-wind-digitalisation/wra-data-model/issues/186)).
   1. `inertial_measurement_unit` (Discussion [#148, 2022-03-31](https://github.com/iea-wind-digitalisation/wra-data-model/discussions/148#discussioncomment-2479643))
   1. `adcp` (Discussion [#148, 2022-10-27](https://github.com/iea-wind-digitalisation/wra-data-model/discussions/148#discussioncomment-3984312))
   1. `ctd` (Discussion [#148, 2022-10-27](https://github.com/iea-wind-digitalisation/wra-data-model/discussions/148#discussioncomment-3984312))
1. To `mast_properties` add `date_from` and `date_to` (Issue [#192](https://github.com/iea-wind-digitalisation/wra-data-model/issues/192)).
1. To `height_reference` add to the enum:
   1. `sea_level` (Discussion [#148, 2022-03-31](https://github.com/iea-wind-digitalisation/wra-data-model/discussions/148#discussioncomment-2479643))
   1. `sea_floor` (Discussion [#148, 2022-04-28](https://github.com/iea-wind-digitalisation/wra-data-model/discussions/148#discussioncomment-2655990))
1. To `vertical_profiler_properties` add a new property:
   1. `device_vertical_orientation` (Discussion [#148, 2022-10-13](https://github.com/iea-wind-digitalisation/wra-data-model/discussions/148#discussioncomment-3871669))
1. To `logger_oem` enum add:
   1. `Nortek` (Discussion [#148, 2022-10-13](https://github.com/iea-wind-digitalisation/wra-data-model/discussions/148#discussioncomment-3871669))
   1. `Teledyne RDI` (Discussion [#148, 2022-10-13](https://github.com/iea-wind-digitalisation/wra-data-model/discussions/148#discussioncomment-3871669))
   1. `Aanderaa` (Discussion [#148, 2022-10-13](https://github.com/iea-wind-digitalisation/wra-data-model/discussions/148#discussioncomment-3871669))
1. To `measurement_units` enum add:
   1. `dbar` (Discussion [#148, 2022-11-10](https://github.com/iea-wind-digitalisation/wra-data-model/discussions/148#discussioncomment-4109570))
   1. `m` (Discussion [#148, 2022-07-27](https://github.com/iea-wind-digitalisation/wra-data-model/discussions/148#discussioncomment-3101355))
   1. `s` (Discussion [#148, 2022-07-27](https://github.com/iea-wind-digitalisation/wra-data-model/discussions/148#discussioncomment-3101355))
   1. `L` (Discussion [#148, 2022-11-10](https://github.com/iea-wind-digitalisation/wra-data-model/discussions/148#discussioncomment-4109570))
   1. `g/L` (Discussion [#148, 2022-11-10](https://github.com/iea-wind-digitalisation/wra-data-model/discussions/148#discussioncomment-4109570))
   1. `g/kg` (Discussion [#148, 2022-11-10](https://github.com/iea-wind-digitalisation/wra-data-model/discussions/148#discussioncomment-4109570))
   1. `ppt` (Discussion [#148, 2022-11-10](https://github.com/iea-wind-digitalisation/wra-data-model/discussions/148#discussioncomment-4109570))
   1. `psu` (Discussion [#148, 2022-11-10](https://github.com/iea-wind-digitalisation/wra-data-model/discussions/148#discussioncomment-4109570))
   1. `S/m` (Discussion [#148, 2022-11-10](https://github.com/iea-wind-digitalisation/wra-data-model/discussions/148#discussioncomment-4109570))
1. To `measurement_type` enum add:
   1. `water_temperature` (Discussion [#148, 2022-04-28](https://github.com/iea-wind-digitalisation/wra-data-model/discussions/148#discussioncomment-2655990))
   1. `salinity` (Discussion [#148, 2022-10-27](https://github.com/iea-wind-digitalisation/wra-data-model/discussions/148#discussioncomment-3984312))
   1. `conductivity` (Discussion [#148, 2022-10-27](https://github.com/iea-wind-digitalisation/wra-data-model/discussions/148#discussioncomment-3984312))
   1. `pressure` (Discussion [#148, 2022-10-27](https://github.com/iea-wind-digitalisation/wra-data-model/discussions/148#discussioncomment-3984312))
   1. `echo_intensity` (Discussion [#148, 2022-10-13](https://github.com/iea-wind-digitalisation/wra-data-model/discussions/148#discussioncomment-3871669))
   1. `signal_to_noise_ratio` (Discussion [#148, 2022-10-13](https://github.com/iea-wind-digitalisation/wra-data-model/discussions/148#discussioncomment-3871669))
   1. `motion_corrected_wind_speed` (Discussion [#148, 2022-03-31](https://github.com/iea-wind-digitalisation/wra-data-model/discussions/148#discussioncomment-2479643))
   1. `motion_corrected_wind_direction` (Discussion [#148, 2022-03-31](https://github.com/iea-wind-digitalisation/wra-data-model/discussions/148#discussioncomment-2479643))
   1. `motion_corrected_vertical_wind_speed` (Discussion [#148, 2022-03-31](https://github.com/iea-wind-digitalisation/wra-data-model/discussions/148#discussioncomment-2479643))
   1. `wave_height` (Discussion [#148, 2022-12-08](https://github.com/iea-wind-digitalisation/wra-data-model/discussions/148#discussioncomment-4345628))
   1. `wave_significant_height` (Discussion [#148, 2022-04-28](https://github.com/iea-wind-digitalisation/wra-data-model/discussions/148#discussioncomment-2655990))
   1. `wave_maximum_height` (Discussion [#148, 2022-04-28](https://github.com/iea-wind-digitalisation/wra-data-model/discussions/148#discussioncomment-2655990))
   1. `wave_direction` (Discussion [#148, 2022-04-28](https://github.com/iea-wind-digitalisation/wra-data-model/discussions/148#discussioncomment-2655990))
   1. `wave_directional_spread` (Discussion [#148, 2022-09-29](https://github.com/iea-wind-digitalisation/wra-data-model/discussions/148#discussioncomment-3764611))
   1. `wave_period` (Discussion [#148, 2022-12-08](https://github.com/iea-wind-digitalisation/wra-data-model/discussions/148#discussioncomment-4345628))
   1. `wave_peak_period` (Discussion [#148, 2022-04-28](https://github.com/iea-wind-digitalisation/wra-data-model/discussions/148#discussioncomment-2655990))
   1. `water_speed` (Discussion [#148, 2022-09-29](https://github.com/iea-wind-digitalisation/wra-data-model/discussions/148#discussioncomment-3764611))
   1. `vertical_water_speed` (Discussion [#148, 2022-10-13](https://github.com/iea-wind-digitalisation/wra-data-model/discussions/148#discussioncomment-3871669))
   1. `water_direction` (Discussion [#148, 2022-09-29](https://github.com/iea-wind-digitalisation/wra-data-model/discussions/148#discussioncomment-3764611))
   1. `height` (Discussion [#148, 2022-11-10](https://github.com/iea-wind-digitalisation/wra-data-model/discussions/148#discussioncomment-4109570))
   1. `water_level` (Discussion [#148, 2022-07-27](https://github.com/iea-wind-digitalisation/wra-data-model/discussions/148#discussioncomment-3101355))
   1. `depth` (Discussion [#148, 2022-07-27](https://github.com/iea-wind-digitalisation/wra-data-model/discussions/148#discussioncomment-3101355))

## [1.1.0-2022.06]

1. To `mast_section_geometry` added:
   1. `lattice_bracing_member_diameter_horizontal_mm` (Issue [#168](https://github.com/iea-wind-digitalisation/wra-data-model/issues/168))
   1. `lattice_bracing_member_diameter_diagonal_mm` (Issue [#168](https://github.com/iea-wind-digitalisation/wra-data-model/issues/168))
   1. DEPRECIATION NOTICE TO `lattice_bracing_member_diameter_mm` (Issue [#168](https://github.com/iea-wind-digitalisation/wra-data-model/issues/168))
   1. `lattice_bracing_member_length_diagonal_mm` (Issue [#170](https://github.com/iea-wind-digitalisation/wra-data-model/issues/170))
   1. `mast_section_height_mm` (Issue [#152](https://github.com/iea-wind-digitalisation/wra-data-model/issues/152))
   1. `number_of_repetitive_patterns_on_face` (Issue [#152](https://github.com/iea-wind-digitalisation/wra-data-model/issues/152))
1. To `interference_structures` added `diameter_of_interference_structure_mm` to capture, for example, a lightning finial diameter. (Issue [#156](https://github.com/iea-wind-digitalisation/wra-data-model/issues/156))
1. To `logger_main_config` added `uncertainty_k_factor`. (Issue [#166](https://github.com/iea-wind-digitalisation/wra-data-model/issues/166))
1. To `measurement_units_id` added:
   1. mph, knots, atm, mmHg, inHg (Issue [#164](https://github.com/iea-wind-digitalisation/wra-data-model/issues/164))
   1. kg/m^3 (THE INCORRECT 'kg/m^2' WILL BE DEPRECIATED IN THE NEXT RELEASE) (Issue [#165](https://github.com/iea-wind-digitalisation/wra-data-model/issues/165))
1. Improve `lattice_face_width` description. (Issue [#157](https://github.com/iea-wind-digitalisation/wra-data-model/issues/157))

## [1.0.0-2022.01]
1. Incorporating the first version of the [Digital Calibration Certificate](./digital_calibration_certificate). (Issue [#77](https://github.com/iea-wind-digitalisation/wra-data-model/issues/77))
1. Renamed `sensor_config` to `logger_measurement_config` (Issue [#68](https://github.com/iea-wind-digitalisation/wra-data-model/issues/68))
1. Renamed `measurement_station_type` enum item `flidar` to `floating_lidar` (Issue [#118](https://github.com/iea-wind-digitalisation/wra-data-model/issues/118))
1. To `calibration_uncertainty` renamed `uncertainty` to `combined_uncertainty` to better reflect what it is. (Issue [#102](https://github.com/iea-wind-digitalisation/wra-data-model/issues/102))
1. In the create table SQL statements contained in file 'iea43_wra_data_model_postgresql.sql' moved `date_from` and `date_to` from the `sensor` table into the `measurement_point_sensor` table. Note: This has no impact on the JSON Schema. (Issue [#79](https://github.com/iea-wind-digitalisation/wra-data-model/issues/79))
1. To `measurement_type` enum, added:
   1. flag (Issue [#74](https://github.com/iea-wind-digitalisation/wra-data-model/issues/74))
   1. tilt (Issue [#74](https://github.com/iea-wind-digitalisation/wra-data-model/issues/74))
   1. u, v and w (Issue [#106](https://github.com/iea-wind-digitalisation/wra-data-model/issues/106))
1. To `sensor_type` enum, added:
   1. thermohygrometer (Issue [#90](https://github.com/iea-wind-digitalisation/wra-data-model/issues/90))
   1. vertical_anemometer (Issue [#90](https://github.com/iea-wind-digitalisation/wra-data-model/issues/90))
1. To `measurement_station_type` enum, added:
   1. solar (Issue [#91](https://github.com/iea-wind-digitalisation/wra-data-model/issues/91))
1. Converted `measurement_type_id` to a definition. (As part of issue [#96](https://github.com/iea-wind-digitalisation/wra-data-model/issues/96))
1. Converted `orientation_reference_id` to a definition. (Issue [#97](https://github.com/iea-wind-digitalisation/wra-data-model/issues/97))
1. Converted `height_reference_id` to a definition. (Issue [#99](https://github.com/iea-wind-digitalisation/wra-data-model/issues/99))
1. To `sensor` object, added:
    1. `classification` (Issue [#88](https://github.com/iea-wind-digitalisation/wra-data-model/issues/88))
1. To `calibration` object, added:
    1. `measurement_type_id` (Issue [#96](https://github.com/iea-wind-digitalisation/wra-data-model/issues/96))
    1. `revision` (Issue [#103](https://github.com/iea-wind-digitalisation/wra-data-model/issues/103))
1. To `logger_main_config`:
   1. added `logger_firmware_version`. (Issue [#87](https://github.com/iea-wind-digitalisation/wra-data-model/issues/87))
   1. removed `logger_model_name` as a required field. (Issue [#109](https://github.com/iea-wind-digitalisation/wra-data-model/issues/109))
   1. added `logger_acquisition_uncertainty`. (Issue [#89](https://github.com/iea-wind-digitalisation/wra-data-model/issues/89))
1. Removed the restriction preventing users from adding additional properties for:
   1. `mast_properties` (Issue [#104](https://github.com/iea-wind-digitalisation/wra-data-model/issues/104))
   1. `mast_section_geometry` (Issue [#104](https://github.com/iea-wind-digitalisation/wra-data-model/issues/104))
   1. `logger_main_config` (Issue [#105](https://github.com/iea-wind-digitalisation/wra-data-model/issues/105))
1. Updated Latitude and Longitude description to be more specific about the coordinate system to use.


## [0.1.1-2021.04]
- Allow additional properties for header section of schema.
- Add version tag to schema
- Correct 'Uncertainty' property spelling under Calibration Uncertainty.
- Add solar to the list of plant types.
- Measurement types, add:
    - air_density
    - resistance
    - power
    - energy
    - albedo
- Measurement Units, add:
    - kg/m^2
    - A
    - W, kW, MW
    - kWh, MWh
- Sensor types, add:
    - albedometer
    - solar_compass
- Add Zenodo webhook

## [0.1.0-2021.01]
- Initial release

