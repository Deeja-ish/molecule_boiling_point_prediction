from src.cleaning import remove_duplicated, remove_labels, fix_category, change_stability, convert_tpsa, drop_invalid_targets
import numpy as np
import pandas as pd
import pytest

dummy_data = pd.DataFrame([
    # 1. Clean baseline row
    {
        "molecule_id": "MOL_0001",
        "molecular_weight": "180.16",
        "logp": -0.5,
        "topological_polar_surface_area": 63.6,
        "boiling_point_c": "250.0",
        "solubility_class": "soluble",
        "stability_class": "high",
        "toxicity_class": "low",
    },
    # 2. Exact duplicate of MOL_0001 (should be dropped)
    {
        "molecule_id": "MOL_0001",
        "molecular_weight": "180.16",
        "logp": -0.5,
        "topological_polar_surface_area": 63.6,
        "boiling_point_c": "250.0",
        "solubility_class": "soluble",
        "stability_class": "high",
        "toxicity_class": "low",
    },
    # 3. Near-duplicate ID of MOL_0001 with logp jitter (should be resolved/dropped)
    {
        "molecule_id": "MOL_0001",
        "molecular_weight": "180.16",
        "logp": -0.48,
        "topological_polar_surface_area": 63.6,
        "boiling_point_c": "250.0",
        "solubility_class": "soluble",
        "stability_class": "high",
        "toxicity_class": "low",
    },
    # 4. Unit strings: Da + K (>500 -> subtract 273.15 = 247.35 °C) + typos
    {
        "molecule_id": "MOL_0002",
        "molecular_weight": "154.25 Da",
        "logp": 2.1,
        "topological_polar_surface_area": 20.2,
        "boiling_point_c": "520.5 K",
        "solubility_class": "poorly_solulbe",
        "stability_class": " modreate ",
        "toxicity_class": "OLW",
    },
    # 5. Unit strings: g/mol + degC + more typos + negative TPSA (should become NaN)
    {
        "molecule_id": "MOL_0003",
        "molecular_weight": "92.14 g/mol",
        "logp": 2.73,
        "topological_polar_surface_area": -12.4,
        "boiling_point_c": "110.6 degC",
        "solubility_class": "POORYL_SOLUBLE",
        "stability_class": "hihg",
        "toxicity_class": "mdoerate",
    },
    # 6. Unit string with C suffix + missing values + typos
    {
        "molecule_id": "MOL_0004",
        "molecular_weight": "1,024.5 g/mol",
        "logp": np.nan,
        "topological_polar_surface_area": np.nan,
        "boiling_point_c": "80.1 C",
        "solubility_class": "slouble",
        "stability_class": "lwo",
        "toxicity_class": "IHGH",
    },

    {
        "molecular_id" : "MOL_0005",
        "molecular_weight" : "67.98",
        "logp" : 7.89,
        "topological_polar_surface_area" : 10.78,
        "boiling_point_c" : "5000",
        "solubility_class" : "poorly_soluble",
        "stability_class" : "low",
        "toxicity_class" : "moderate"
    },

    {
        "molecular_id" : "MOL_0005",
        "molecular_weight" : "67.98",
        "logp" : 7.89,
        "topological_polar_surface_area" : 10.78,
        "boiling_point_c" : "4000",
        "solubility_class" : "poorly_soluble",
        "stability_class" : "low",
        "toxicity_class" : "moderate"
    }
])


#  the cleaning function
def complete_cleaning(data):
    data = remove_duplicated(data)
    data = remove_labels(data)
    data = fix_category(data)
    data = change_stability(data)
    data = convert_tpsa(data)
    data = drop_invalid_targets(data)

    return data

def test_dummy_data():
    cleaned_data = complete_cleaning(dummy_data)
    # check the lenght
    assert len(cleaned_data) == 4

    # check the molecular weight
    assert cleaned_data['molecular_weight'].iloc[1] == pytest.approx(154.25)
    assert cleaned_data['molecular_weight'].iloc[2] == pytest.approx(92.14)

    # check the boiling point
    assert cleaned_data['boiling_point_c'].iloc[1] == pytest.approx(247.35)
    assert cleaned_data['boiling_point_c'].iloc[2] == pytest.approx(110.6)

    # check the category
    assert set(cleaned_data['stability_class'].unique()) == {'low', 'high', 'moderate'}
    assert set(cleaned_data['toxicity_class'].unique()) == {'low', 'high', 'moderate'}

    # check the solubility class 
    assert set(cleaned_data['solubility_class'].unique()) == {'soluble', 'poorly_soluble'}

    # check the topological column
    assert not (cleaned_data['topological_polar_surface_area'] < 0).any()

