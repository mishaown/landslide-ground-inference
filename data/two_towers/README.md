# Two Towers, California

The local copy and peer ZIP contain the original `monitoring_data.csv` plus
observation-only `development_daily.csv` (366 calendar days) and
`monitoring_daily.csv` (660 calendar days through 21 July 2017). Sensor gaps
remain missing. The reader uses the original hourly CSV; daily files provide
inspectable processed inputs. None is uploaded to GitHub.

Download `monitoring_data.csv` from the USGS release
[Data from in-situ landslide monitoring, Trinity County, California](https://doi.org/10.5066/F7GF0SFS)
([provider record](https://www.sciencebase.gov/catalog/item/59767913e4b0ec1a4887871b))
and save it in this folder with that file name. Retain the provider metadata.
The physical study is Schulz et al. (2018),
[10.1002/2017GL076807](https://doi.org/10.1002/2017GL076807).

Required original columns include `time_Pacific_Standard_Time`,
`hourly_rainfall_mm/hr`, `lower_deep_head_m` and
`cumulative_landslide_displacement_mm`; the reader also retains the contextual
stress and vertical-length columns present in the original CSV. Timestamps use
the provider's fixed Pacific Standard Time convention. Head is above the mapped
landslide base and is converted at 9.80665 kPa/m. The extra baseline is fixed at
zero. Displacement is converted from mm to relative metres.

Development is 1 October 2015--30 September 2016. Primary replay is
1 October 2016--31 March 2017; the separately declared active extension ends
21 July 2017. These are reproductions of already examined periods. The extension
retains the primary fits. Daily rain needs 23 hourly readings; pressure/motion
medians need 18. The fixed stress setting and omitted variable swelling
resistance are described in the manuscript.
