# Molecular data

## This is a syntethic dataset for a linear regression project of predicting the boling point of molecules from the given features

* Total rows = 5100
* Total columns = 20
* Duplicated values = 22 (I have confirm that these are indeed duplicated of other rows and all the data is duplicated equally)

### Data inspection

### Molecular ID

* Description: This column is the index colum for every rows it has all unique values.
* Unknow Values: No unknow values in this column and all values are  i have 5000 unique values in this column with 100 duplicates
* Data Type: String
* Duplicated: I have 100 duplicates of molecular id - 22 exact row duplicated i have 78 molecular id that are duplicated but the other columns values are not duplicates of other rows. After futhur inspecting these rows i see that they are almost exactly similar all the values from all the colums are the same the values only differ from the logp column and the raw_lab_notes which i think is understandable as the data is sythetically generated.

### Smiles

* Description: This column is the molecular formular of the compounds.
* Unknow Values: No unknow values in this column i have 3324 unique counts.
* Data Type: String

### inchikey

* Description: This column is like a unique identifier for the molecules.
* Unknow Values: I have 216 Null values with 4.23% of null percentage.
* Data Type: String

### Molecular Weights

* Description: This column is molecular weights of the molecules
* Unknow Values: No unknow values in this column and i have 4916 unique values.
* Data Type: String
* the datatype is string which means that some rows contains string values
* I have 87 rows for the molecular weight that contains units some are in `Da` while some are `g/mol`.

### Log P

* Description: This colum represents the hydrophobicity of the molecules.
* Unknow Values: There are 207 unique values in this column. percentage 4.05. 3023 unique values in this column.
* Data Type: float
* Negetive Values: contains negetive values
* Histogram observation : Bell shaped can be filled with mean.

### Topological Polar Surface area

* Description: This is the surface area of the molecules.
* Unknow Values: I have 215 null values. 4.21% of null. 3787 unique values
* Data Type: float
* Negetive Values: Contains negetive values
* Histogram observarion: Righ skewed with possible outliers

### Hydrogen Bond Donors

* Description: The part of the molecule that behaves like acid as they are the proton donors.
* Unknow Values: No unknow values. 9 unique values.
* Data Type: integer

### Hydrogen Bond Acceptors

* Description: The part of the molecule that behaves like base as they are the proton acceptors.
* Unknow Values:no Unknow values. 13 unique values
* Data Type: integer

### Rotatable Bonds

* Description: The part of the molecules that are rotatable. Reperesenting molecular flexibility.
* Unknow Values: No unknow values. 12 unique values
* Data Type: Integer

### Aromatic Ring Count

* Description: The part of the molecule that is aromatic
* Unknow Values: No unknow values. 4 unique values
* Data Type: Integer

### Partial Charge Summary

* Description: The charge on the molecule.
* Unknow Values: No unknown values. 3527 unique values.
* Data Type: Float
* Negetive values: Yes
* Histogram observation: Bell shaped

### Dipole Proxy

* Description:
* Unknow Values:210 null counts. 4.12% of null. 3200 unique values
* Data Type: Float
* Histogram observation: Right skewed can be filled with the mean

### Homo Lumo Proxy

* Description: The Electronic Property Indicator.
* Unknow Values: 188 null counts. 3.68% of null. 2274 unique values.
* Data Type: Float
* Histogram observation: Bell shaped
* Min value: 3.069000 Max value: 7.883000. the distributions is a little bit right skewwed with most values arount 5*7

### Boiling Point C Target

* Description: The boiling point of the molecules.
* Unknow Values: No unknow values in this column.
* Data Type: String
* the datatype is string which means that some rows contains string values
* I have 114 rows here that has units some are in `degC` some in `C` and some in `K`. All values of this rows are above 500 which i find not normal that values above 500 in degree celcius for molecules

### Melting Point

* Description: The melting point of the molecules.
* Unknow Values: 212 unknow values. 4391 unique values. 4.21% of null values
* Data Type: Float
* Histogram observations: Bell shaped
* The min and max of this column is questionable a min less than 100 and a max > 500 suggests that the units are different some are celcius and some are kelvin.

### Solubility Class

* Description: The solubility class of the molecules.
* Unknow Values: No unknown values 24 unique counts
* Data Type: String
* i have only to distinct solubility class soluble and poorly soluble but in the data due to misspellings i have 24 distinct unique values

### Stability Class

* Description: The stability class of the molecules.
* Unknow Values: No unknow values. 21 unique values.
* Data Type: String
* I have only 3 distinct categories here as well low, moderate and high but the data shows 21 due to misspellings.

### Toxicity Class

* Description: The toxic state of the molecules.
* Unknow Values: No unknown values. 18 unique values
* Data Type: String
* I have only three distinct categories low, moderate and high but in the data due to misspellings i have 18 distinct values

### Synthesis Difficulty Score

* Description: The estimated difficulty level of synthesising the molecule
* Unknow Values: No unknown values. 553 unique values.
* Data Type: Float
* Histogram observation: Bell shaped

### Raw Lab Notes

* Description: Notes regarding each molecule
* Unknow Values: 3597 unknow rows. 70.52 percent of unknow values. 10 unique values
* Data Type: String.
