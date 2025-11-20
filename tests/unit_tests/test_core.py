from python_template_repo import CoreEnum, CoreModel, Input, Output


def test_core_model_creation() -> None:
    """Test that a CoreModel can be created."""
    model = CoreModel(
        id="1",
        str_field="test_string",
        int_field=42,
        enum_field=CoreEnum.OPTION_B,
    )
    assert model.id == "1"
    assert model.str_field == "test_string"
    assert model.int_field == 42
    assert model.enum_field == CoreEnum.OPTION_B


def test_input_base_class() -> None:
    """Test that Input base class can be instantiated."""
    input_data = Input()
    assert isinstance(input_data, Input)


def test_output_base_class() -> None:
    """Test that Output base class can be instantiated."""
    output = Output()
    assert isinstance(output, Output)
