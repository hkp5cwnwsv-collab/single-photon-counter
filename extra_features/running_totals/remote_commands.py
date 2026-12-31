"""What scripts can ask Running Totals to do. The text in quotes under each function is its help text.
A script sends the feature's name first: running_totals.totals"""

def totals(feature, rest):
    """totals: the total counts and average rates since Start"""
    if feature.latest is None:
        raise ValueError("No totals yet. Take a measurement first.")
    return feature.latest

COMMANDS = {"totals": totals}

#Settings a script can read and change: "name": (get, set), with get(feature) and set(feature, value). This feature has none
SETTINGS = {}