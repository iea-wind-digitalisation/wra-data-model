import copy
import json
import os
from enum import Enum, StrEnum

import pytest
from pydantic import ValidationError

from wra_data_model_pydantic import model as model_module
from wra_data_model_pydantic.model import (
    DeviceVerticalOrientation,
    DigitalProtocolType,
    HeightReference,
    IeaWindResourceAssessmentDataModel,
    MastGeometryId,
    MeasurementUnits,
    MountingTypeId,
    OrientationReference,
    PlantType,
    SensorTypeId,
)

# The nine enumerations the schema spells as a string enum permitting null. Without the
# post-generation patch in generate_model.py each is a plain Enum carrying a synthetic
# NoneType_None member, which does not compare equal to a string or serialise as one.
NULLABLE_ENUMS = [
    DeviceVerticalOrientation,
    DigitalProtocolType,
    HeightReference,
    MastGeometryId,
    MeasurementUnits,
    MountingTypeId,
    OrientationReference,
    PlantType,
    SensorTypeId,
]

# The repository root, three levels up from this file (tools/pydantic_model/tests).
REPO_ROOT = os.path.abspath(os.path.join(os.path.dirname(__file__), "..", "..", ".."))
DEMO_DATA_DIR = os.path.join(REPO_ROOT, "demo_data")


def get_demo_data_files() -> list[str]:
    return [
        os.path.join(DEMO_DATA_DIR, file_name) for file_name in os.listdir(DEMO_DATA_DIR) if file_name.endswith(".json")
    ]


def load_demo_document() -> dict:
    with open(os.path.join(DEMO_DATA_DIR, "iea43_wra_data_model.json")) as f:
        return json.load(f)


def test_demo_data_files_are_discovered() -> None:
    """Guard against an empty parametrisation, which would otherwise report as a pass."""
    assert len(get_demo_data_files()) > 0


@pytest.mark.parametrize("file_path", get_demo_data_files())
def test_demo_data_validates(file_path: str) -> None:
    with open(file_path) as f:
        data = json.load(f)
    wra_data_model = IeaWindResourceAssessmentDataModel.model_validate(data)
    assert wra_data_model is not None


def test_duplicate_items_in_a_unique_array_are_rejected() -> None:
    """The schema marks `measurement_point` as uniqueItems, so duplicates must not validate."""
    data = load_demo_document()
    measurement_points = data["measurement_location"][0]["measurement_point"]
    measurement_points.append(copy.deepcopy(measurement_points[0]))

    with pytest.raises(ValidationError, match="List items must be unique"):
        IeaWindResourceAssessmentDataModel.model_validate(data)


def test_distinct_items_in_a_unique_array_are_accepted() -> None:
    """Positive control for the uniqueness check: near-identical but distinct items are valid."""
    data = load_demo_document()
    measurement_points = data["measurement_location"][0]["measurement_point"]
    duplicate = copy.deepcopy(measurement_points[0])
    duplicate["name"] = f"{duplicate['name']}_distinct_copy"
    measurement_points.append(duplicate)

    assert IeaWindResourceAssessmentDataModel.model_validate(data) is not None


def test_invalid_classification_is_rejected() -> None:
    """`classification` carries a regex pattern in the schema, e.g. 1.2A."""
    data = load_demo_document()
    for measurement_point in data["measurement_location"][0]["measurement_point"]:
        for sensor in measurement_point.get("sensor") or []:
            sensor["classification"] = "1.2X"

            with pytest.raises(ValidationError, match="String should match pattern"):
                IeaWindResourceAssessmentDataModel.model_validate(data)
            return

    pytest.fail("no sensor found in the demo data to exercise the classification pattern")


def test_valid_classification_is_accepted() -> None:
    """Positive control for the classification pattern, including the two-digit class index."""
    data = load_demo_document()
    for measurement_point in data["measurement_location"][0]["measurement_point"]:
        for sensor in measurement_point.get("sensor") or []:
            sensor["classification"] = "10.32S"

            assert IeaWindResourceAssessmentDataModel.model_validate(data) is not None
            return

    pytest.fail("no sensor found in the demo data to exercise the classification pattern")


@pytest.mark.parametrize("enumeration", NULLABLE_ENUMS, ids=lambda enumeration: enumeration.__name__)
def test_nullable_enumerations_are_string_enumerations(enumeration: type[StrEnum]) -> None:
    """A nullable enumeration must still behave as a string, so downstream code needs no `.value`."""
    assert issubclass(enumeration, StrEnum)
    assert None not in [member.value for member in enumeration]


def test_every_enumeration_is_a_string_enumeration() -> None:
    """No enumeration may be a plain Enum, whatever the schema spelling that caused it.

    The nullable spelling above is one cause; an enum branch declaring no `type` is
    another, as the generator then cannot tell the members are strings. Guarding the whole
    module catches both, and any further spelling a schema change introduces.
    """
    plain = [
        name
        for name, attribute in vars(model_module).items()
        if isinstance(attribute, type)
        and issubclass(attribute, Enum)
        and attribute.__module__ == model_module.__name__
        and not issubclass(attribute, StrEnum)
    ]
    assert plain == []


def test_no_enumeration_carries_a_synthetic_null_member() -> None:
    """The generator's `NoneType_None` fallback is redundant, as every such field is `... | None`."""
    carrying = [
        name
        for name, attribute in vars(model_module).items()
        if isinstance(attribute, type) and issubclass(attribute, Enum) and "NoneType_None" in attribute.__members__
    ]
    assert carrying == []


def test_a_nullable_enumeration_member_compares_equal_to_its_string() -> None:
    assert MountingTypeId.goal_post == "goal_post"
    assert json.dumps({"mounting_type": MountingTypeId.goal_post}) == '{"mounting_type": "goal_post"}'


def test_a_null_enumeration_value_parses_as_none() -> None:
    """A null in a data file must reach Python as None, not as an enumeration member."""
    data = load_demo_document()
    mounting_arrangement = data["measurement_location"][0]["measurement_point"][0]["mounting_arrangement"][0]
    mounting_arrangement["mounting_type_id"] = None

    wra_data_model = IeaWindResourceAssessmentDataModel.model_validate(data)
    mounting_arrangements = wra_data_model.measurement_location[0].measurement_point[0].mounting_arrangement
    assert mounting_arrangements is not None
    assert mounting_arrangements[0].mounting_type_id is None


def test_a_nullable_enumeration_round_trips_through_the_model() -> None:
    """Serialisation must still emit the plain string the schema declares."""
    data = load_demo_document()
    wra_data_model = IeaWindResourceAssessmentDataModel.model_validate(data)
    dumped = wra_data_model.model_dump(mode="json")
    mounting_arrangement = dumped["measurement_location"][0]["measurement_point"][0]["mounting_arrangement"][0]
    assert mounting_arrangement["mounting_type_id"] == "goal_post"
