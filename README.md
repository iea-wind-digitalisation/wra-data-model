
<img src="/images/Task 43_Bkg-3.png">

[![Mentioned in Awesome Wind](https://awesome.re/mentioned-badge.svg)](https://github.com/iea-wind-digitalisation/awesome-wind)

# Digital WRA Data Standards

This repository is for the work, carried out by IEA Wind Task 43, on standardizing digital tools in wind resource 
assessment (WRA). It currently consists of data models for wind resource measurements (_WRA Data Model_) and 
digital calibration certificates. Along with associated tools, these are intended as universal building blocks for 
wind energy yield assessment applications.

## Mission
_**"Our mission is to make the energy yield assessment process more efficient, transparent and reproducible 
through digitizing and automation."**_

## What is a "Data Model"?
A data model is an abstract model of real-world entities that organizes elements of data and standardizes how they 
relate to one another. In this instance, the _WRA Data Model_ standardizes how properties of a wind resource measurement station (e.g. 
latitude, longitude, anemometer serial number, installation height, logger slope, logger offset, etc.) are recorded and 
how all the properties relate to each other. An implementation of the data model therefore describes how a specific met mast was 
installed, how the sensors were mounted on that met mast, how these sensors were programmed into the logger and how 
all these properties may have changed over time.

For more information on the definition of a Data Model and other terminology such as Schema, please see the 
[Task 43 Glossary](https://iea-task-43.gitbook.io/iea-task-43-glossary/terms/data-model).

<br>

# The WRA Data Model

The _WRA Data Model_ provides the instructions for how to digitally represent the configuration of an installed met mast, lidar, sodar, 
floating lidar or solar measurement station. An implementation of the data model therefore can contain the latitude and 
longitude of where the met mast was installed. At what height is a wind speed measurement been made and by what 
sensor. How is this sensor mounted onto the mast. How the sensor is connected to the logger and how this logger channel
is programmed (i.e. what slope and offset values are programmed into the logger). And how all these properties 
may have changed over time.

To learn more about the _WRA Data Model_, please read Amit Bohara's 
[introduction](https://github.com/iea-wind-digitalisation/wra-data-model/wiki/Task-43-WRA-Data-Model---An-introduction)
in the Wiki section of this GitHub repository.

JSON ([JavaScript Object Notation](https://www.json.org/)) is used to implement the _WRA Data Model_ and 
[JSON Schema](https://json-schema.org/) is used to express the _WRA Data Model_. The JSON Schema file, located at 
[./schema/iea43_wra_data_model.schema.json](./schema/iea43_wra_data_model.schema.json), is the 
_WRA Data Model_. It can be thought of as a blueprint for how an implementation of the data model can be described with 
the JSON data-interchange format. See Figure 1 below for a snippet of an example implementation.

![example_implementation](https://user-images.githubusercontent.com/25622575/211047742-e83ee47b-d756-4e5e-a48f-cfb3d2fa00c6.png)
<br>
_Figure 1: Example implementation of the WRA Data Model._

The following tools are part of this undertaking:

- [WRA Data Model](./schema/iea43_wra_data_model.schema.json): This JSON Schema file is the _WRA Data Model_. It describes 
  how a JSON file that describes wind resource measurement data should be composed.

- [Documentation](https://iea-wind-digitalisation.github.io/wra-data-model/docs/schema_doc.html): HTML documentation for the _WRA Data Model_ created directly from the JSON Schema.

- [Form App](https://iea-wind-digitalisation.github.io/wra-data-model/): This app shows a form that is modeled after the 
  JSON Schema and can create JSON data out of your inputs that is in accordance with the _WRA Data Model_.

- [Python Data Model Loading Example](./tools/load_demo_schema.ipynb): This notebook shows how to read an example file that 
  uses the _WRA Data Model_ with Python. [![Binder](https://mybinder.org/badge_logo.svg)](https://mybinder.org/v2/gh/iea-wind-digitalisation/wra-data-model/master?filepath=.%2Ftools%2Fload_demo_schema.ipynb)

- [Pydantic Data Model](./tools/pydantic_model): A Python implementation of the _WRA Data Model_, generated from the JSON Schema. It validates and parses JSON data files against the _WRA Data Model_ and provides code completion and type checking in modern IDEs.

## Dissemination
The IEA Wind team is actively working to disseminate information and improve user experience. 
The [Wiki](https://github.com/iea-wind-digitalisation/wra-data-model/wiki) tab in this GitHub repository is the starting 
point to learn more via tutorials, recorded presentations, videos and more.

- [Wiki](https://github.com/iea-wind-digitalisation/wra-data-model/wiki)

<br>

# The Digital Calibration Certificate Data Model

As a requirement resulting from the development of the _WRA Data Model_, a 
[digital calibration certificate](./digital_calibration_certificate) is introduced as a complementary standard. This 
standard currently supports anemometer calibration certificates according to IEC 61400-12-1:2017.

The Digital Calibration Certificate has its own independent versioning which differs from the overall repository 
release version. Please see the release notes for details on which schema version is included in each release. 

<br>

# Floating Lidar File Format

The [floating lidar file format](./floating_lidar_file_format) section contains a proposed standardised file format for 
floating lidar data delivery. Developed in collaboration with floating lidar OEMs, this format aims to support 
consistent and efficient processing of floating lidar datasets from OEMs to data consumers. It defines a common 
structure for specifying key measurements and metadata in a clear, machine-readable format.

The Floating Lidar File Format has its own independent versioning which differs from the overall repository 
release version. Please see the release notes for details on which schema version is included in each release. 

<br>

# Contributing to the Standard
We welcome all contributions including issue reporting, new features and bug fixes.   For full details see the contributing 
guidelines and other resources below:

- [Contribution Guidelines](./contributing.md)
- [Issue Log](https://github.com/iea-wind-digitalisation/wra-data-model/issues) where you can ask for new features or inform us of any bugs.
- [Kanban board](https://github.com/iea-wind-digitalisation/wra-data-model/projects/1) showing what issues are been worked on, completed or yet to do.
- [Meeting Notes](https://github.com/iea-wind-digitalisation/wra-data-model/discussions/129#discussion-3748501) of our regular meetings.

# Getting Help

Please file a new issue in this repository with questions or concerns you might have. If you would like to chat directly with the contributors, please join our Slack channel at [ieawinddigitalization.slack.com](https://ieawinddigitalization.slack.com/).

You can find out more about the IEA Wind TCP working group behind this work at [Task 66 - Digitalisation](https://iea-wind.org/task66/), which continues the work started under Task 43.


## Pipeline Status
| Pipeline | Status | Result |
|:---------|:-------|:-------|
| Documentation | ![Compile Documentation to HTML](https://github.com/iea-wind-digitalisation/wra-data-model/workflows/Compile%20Documentation%20to%20HTML/badge.svg) | [Documentation](https://iea-wind-digitalisation.github.io/wra-data-model/docs/schema_doc.html) |
| Form App | ![Deploy Form App to GitHub Pages](https://github.com/iea-wind-digitalisation/wra-data-model/workflows/Deploy%20Form%20App%20to%20GitHub%20Pages/badge.svg) | [Form App](https://iea-wind-digitalisation.github.io/wra-data-model/) |
| Pydantic Data Model | ![Python Model Build, Lint, and Test](https://github.com/iea-wind-digitalisation/wra-data-model/workflows/Python%20Model%20Build%2C%20Lint%2C%20and%20Test/badge.svg) | [Pydantic Data Model](./tools/pydantic_model) |
