# Johnson Creek, Oregon

The local copy and peer ZIP contain observation-only `development_daily.csv`
(365 days) and `monitoring_daily.csv` (547 days). Fitting can use these directly,
without Excel or the original workbook. The files are excluded from GitHub.

Obtain Appendix A of Schulz and Ellis (2007),
[USGS Open-File Report 2007-1127](https://doi.org/10.3133/ofr20071127),
and save the original workbook here as `Appendix_A.xls`.
Installation and geometry are documented in
[DOGAMI O-04-05](https://d3itl75cn7661p.cloudfront.net/dogami/ofr/O-04-05.pdf).

The comparison uses LT1 cable extension and pressure with LT3 rainfall.
Preparation converts rainfall to mm/day, pressure to kPa, and relative extension
to metres. The pressure is at the sensor; the fitted correction is bounded by
0--2 m of water head. Local basal inclination and sensor placement follow the
documented cross-section rather than a whole-slide strength estimate.

Development is 1 October 2005--30 September 2006; replay is
1 October 2006--31 March 2007. The latter has already been examined in the study.
Optionally run `prepare-data` with the original workbook to rebuild the daily
CSVs outside the repository. Original
source terms govern the workbook, independently of this package's software licence.
