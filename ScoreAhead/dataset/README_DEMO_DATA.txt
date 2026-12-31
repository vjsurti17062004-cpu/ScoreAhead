DEMO DATASET FOR PROJECT TESTING
==================================

sample_dataset.csv contains synthetically generated (fake) historical
student records, created only so the RandomForestRegressor model can be
trained and demonstrated for this Minor Project.

It does NOT contain real GTU student data.

Replace this file with actual historical student records (same column
format) when real data becomes available. Do not claim high accuracy
figures obtained from this demo data as representative of real-world
performance.

Required CSV columns:
  student_id,
  sem1_spi, sem1_cpi, sem1_attendance, sem1_backlogs, sem1_grade_avg,
  sem2_spi, sem2_cpi, sem2_attendance, sem2_backlogs, sem2_grade_avg,
  sem3_spi   <- target column, actual Semester 3 SPI (training only)
