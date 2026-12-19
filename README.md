The United States has about 78,000 utility-scale wind turbines, and a quarter of them stand in Texas. Turbines keep getting bigger: in projects completed in 2025, the turbines with known specifications averaged 4.1 megawatts, with a 143-metre rotor on a 102-metre tower, against 1.5 megawatts and an 81-metre rotor in 2005. Sixty offshore turbines of about 12 megawatts each lift that average; land-based turbines in 2025 averaged 3.8 megawatts, two and a half times the 2005 figure. This dataset gives the location, project, make, model, capacity and size of every turbine in the US Wind Turbine Database, from the US Geological Survey, Lawrence Berkeley National Laboratory and American Clean Power.

## What stands out

- **Texas has 19,900 turbines with 44 gigawatts of capacity**, more than the next three states (Iowa, Oklahoma and Kansas) together.
- **The tallest turbines are offshore**: Vineyard Wind's GE Haliade-X turbines off Massachusetts reach 248 metres to the blade tip. The database lists 129 offshore turbines.
- **2020 was the biggest year for new capacity**: projects completed that year added 6,200 turbines and 17 gigawatts.

## Data

- `data/us-wind-turbines.csv`: one row per turbine: state and county, project name, year it came online and size, manufacturer and model, rated capacity, hub height, rotor diameter, swept area and total height, whether it has been retrofitted or is offshore, USWTDB's confidence in its attributes and location, and its longitude and latitude.
- `data/us-wind-turbines-by-year.csv`: turbines by the year their project came online: how many, their total capacity, average capacity, hub height and rotor diameter, and how many are offshore.

The database covers land-based and offshore turbines in utility-scale projects, with positions checked against aerial imagery; it leaves out most small turbines and aims to remove decommissioned ones, so early years count mostly turbines still standing. About 5,000 turbines have no known capacity, including about half of those in 2025 projects, so recent averages rest on the turbines with known specifications. Capacities can reflect later retrofits. Offshore turbines in federal waters have no state. The latest year is incomplete, and 842 turbines with no known project year are left out of the summary by year.

## Source and licence

Hoen, B.D., Diffendorfer, J.E., Rand, J.T., Kramer, L.A., Garrity, C.P., and Hunt, H.E., [United States Wind Turbine Database](https://energy.usgs.gov/uswtdb/) (version 9.1, 28 September 2026): US Geological Survey, American Clean Power Association and Lawrence Berkeley National Laboratory data release, doi:10.5066/F7TX3DN0. Methods: Rand et al. (2020), Scientific Data 7, 15. The data release lists no use constraints, and USGS data releases are in the US public domain; please credit the USWTDB.

## Upkeep

Updated quarterly. The USWTDB team publishes a new version every few months; a GitHub Actions job runs monthly, rebuilds both files with `python3 scripts/build.py` (standard library only), runs a data check (no empty, shrunken or reshaped file) and commits to the main branch if it passes. The figures quoted above are from version 9.1.
