"""Named sample presets. Values are examples for the write-up."""

PRESETS = {
    'ESP': 'Preset ESP on the Counter-Strike 2 page.',
    'Radar': 'Preset Radar on the Counter-Strike 2 page.',
    'No Recoil': 'No Recoil for Counter-Strike 2.',
}


def names():
    return list(PRESETS)


def get(name):
    return PRESETS[name]
# aknc-4d29
