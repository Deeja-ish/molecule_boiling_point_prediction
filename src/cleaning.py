"""
Here is the cleaning the rules i will have to apply
- Remove duplicates
- Remove the unit labels in the molecular weights and boiling point columns for all boiling points greater that 500 remove 273.5K and fix their datatype to float
- Fix all the categorical column labels for the solubility class, stability class and toxicity class
"""
import pandas as pd 
import numpy as np 

# remove duplicates 
def remove_duplicated(data):
    return data.drop_duplicates(subset=['molecule_id'], keep="first").copy()

# Remove the unit unit labels for the molecular weights and the boiling point
def remove_labels(data):
    data = data.copy()
    for col in ['molecular_weight', 'boiling_point_c']:
        data[col] = data[col].astype(str).str.replace(",", "", regex=False).str.extract(r'([-+]?\d*\.?\d+(?:[eE][-+]?\d+)?)', expand=False)
        data[col] = pd.to_numeric(data[col], errors='coerce')

    mask = data['boiling_point_c'] > 500
    data.loc[mask, 'boiling_point_c'] = data.loc[mask, 'boiling_point_c'] - 273.15

    return data


# fix the category change from the stability and the toxicity columns 
def fix_category(data):
    data = data.copy()
    cleaning = {
        "olw" : "low",
        "lwo" : "low",
        "modreate" : "moderate",
        "mdoerate" : "moderate",
        "hihg" : "high",
        "hgih" : "high",
        "moedrate" : "moderate",
        "ihgh" : "high",
        "modearte" : "moderate",
        "omderate" : "moderate",
        "moderaet" : "moderate",
        "moedrate" : "moderate",
        "modertae" : "moderate",

    }
    for col in ['stability_class', "toxicity_class"]:
        data[col] = data[col].astype(str).str.lower().str.strip().replace(cleaning)
    return data


# Fix the category change from the stability column
def change_stability(data):
    data = data.copy()
    cleaning = {
        "poorly_solulbe" : "poorly_soluble",
        "pooryl_soluble" : "poorly_soluble",
        "oporly_soluble"  : "poorly_soluble",
        "poroly_soluble" : "poorly_soluble",
        "poorl_ysoluble" : "poorly_soluble",
        "poolry_solub" : "poorly_soluble",
        "soulble" : "soluble",
        "poorly_solubel" : "poorly_soluble",
        "poorly_solbule" : "poorly_soluble",
        "osluble" : "soluble",
        "slouble" : "soluble", 
        "poorlys_oluble"  : "poorly_soluble",
        "poorly_soulble" : "poorly_soluble",    
        "solbule" : "soluble",
        "solulbe" : "soluble",
        "poorly_osluble" : "poorly_soluble",    
        "poorly_slouble" : "poorly_soluble",
        "solubel" : "soluble",
        "poolry_soluble" : "poorly_soluble",
    }

    data['solubility_class'] = data['solubility_class'].astype(str).str.lower().str.strip().replace(cleaning)

    return data 

# convert negetive TPSA to NaN
def convert_tpsa(data):
    data = data.copy()
    negetive_values = data['topological_polar_surface_area'] < 0 
    data.loc[negetive_values, "topological_polar_surface_area"] = data.loc[negetive_values, "topological_polar_surface_area"] = np.nan
    return data

# drop negetive high boiling_point_values
def drop_invalid_targets(data):
    data = data.copy()
    return data[(data['boiling_point_c'].notna()) & (data['boiling_point_c'] >= -273.15) & (data['boiling_point_c'] <= 1000)].copy()