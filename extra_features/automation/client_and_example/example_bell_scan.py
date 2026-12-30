"""Example: takes one measurement for each pair of wave plate angles, all saved in one CSV file.

Open the app first, then run:  python example_bell_scan.py
For each pair it asks you to turn the wave plates by hand. With motorized mounts,
replace the input(...) line with the code that moves them.
"""

from photon_counter_client import PhotonCounter

#(A, B) half wave plate angles in degrees. Change these to the settings your experiment needs.
#A half wave plate turns the polarization by twice its angle, so 22.5 deg on the plate = 45 deg polarization.
ANGLE_PAIRS = [(0, 11.25), (0, 33.75), (22.5, 11.25), (22.5, 33.75)]

with PhotonCounter() as counter:
    counter.set("groups", "bell")
    counter.set("collection_time", 10.0)
    counter.set("runs", 1)
    counter.set("export_wave_plate_angles", True)
    counter.set("save_coincidences", True)

    for i, (a,b) in enumerate(ANGLE_PAIRS):
        input(f"Set A to {a} deg and B to {b} deg, then press Enter...")
        counter.set("a_hwp_angle", a)
        counter.set("b_hwp_angle", b)
        counts = counter.measure(new_file=(i==0))
        print(f"A = {a:>5} deg  B = {b:>5} deg  ", counts["coincidences"])

    print("Done, Saved to", counter.wait_finished()["counts_file"])