"""US Cities and States to Timezone Mapping"""

# Comprehensive mapping of US cities and states to IANA timezones
# Format: (city_name, state_abbr) -> timezone_identifier
US_CITY_TIMEZONES = {
    # Eastern Time Zone (ET)
    ("new york", "ny"): "America/New_York",
    ("boston", "ma"): "America/New_York",
    ("philadelphia", "pa"): "America/New_York",
    ("washington", "dc"): "America/New_York",
    ("baltimore", "md"): "America/New_York",
    ("atlanta", "ga"): "America/New_York",
    ("charlotte", "nc"): "America/New_York",
    ("miami", "fl"): "America/New_York",
    ("orlando", "fl"): "America/New_York",
    ("jacksonville", "fl"): "America/New_York",
    ("tampa", "fl"): "America/New_York",
    ("detroit", "mi"): "America/Detroit",
    ("columbus", "oh"): "America/New_York",
    ("pittsburgh", "pa"): "America/New_York",
    ("buffalo", "ny"): "America/New_York",
    ("rochester", "ny"): "America/New_York",

    # Central Time Zone (CT)
    ("chicago", "il"): "America/Chicago",
    ("houston", "tx"): "America/Chicago",
    ("dallas", "tx"): "America/Chicago",
    ("austin", "tx"): "America/Chicago",
    ("san antonio", "tx"): "America/Chicago",
    ("fort worth", "tx"): "America/Chicago",
    ("memphis", "tn"): "America/Chicago",
    ("nashville", "tn"): "America/Chicago",
    ("louisville", "ky"): "America/Chicago",
    ("minneapolis", "mn"): "America/Chicago",
    ("st. louis", "mo"): "America/Chicago",
    ("kansas city", "mo"): "America/Chicago",
    ("new orleans", "la"): "America/Chicago",
    ("baton rouge", "la"): "America/Chicago",
    ("milwaukee", "wi"): "America/Chicago",
    ("madison", "wi"): "America/Chicago",
    ("des moines", "ia"): "America/Chicago",
    ("oklahoma city", "ok"): "America/Chicago",
    ("tulsa", "ok"): "America/Chicago",
    ("fargo", "nd"): "America/Chicago",
    ("bismarck", "nd"): "America/Chicago",

    # Mountain Time Zone (MT)
    ("denver", "co"): "America/Denver",
    ("phoenix", "az"): "America/Phoenix",
    ("salt lake city", "ut"): "America/Denver",
    ("albuquerque", "nm"): "America/Denver",
    ("santa fe", "nm"): "America/Denver",
    ("el paso", "tx"): "America/Denver",
    ("flagstaff", "az"): "America/Denver",
    ("billings", "mt"): "America/Denver",
    ("missoula", "mt"): "America/Denver",
    ("boise", "id"): "America/Boise",
    ("pocatello", "id"): "America/Boise",
    ("cheyenne", "wy"): "America/Denver",

    # Pacific Time Zone (PT)
    ("los angeles", "ca"): "America/Los_Angeles",
    ("san francisco", "ca"): "America/Los_Angeles",
    ("san diego", "ca"): "America/Los_Angeles",
    ("sacramento", "ca"): "America/Los_Angeles",
    ("san jose", "ca"): "America/Los_Angeles",
    ("fresno", "ca"): "America/Los_Angeles",
    ("long beach", "ca"): "America/Los_Angeles",
    ("oakland", "ca"): "America/Los_Angeles",
    ("seattle", "wa"): "America/Los_Angeles",
    ("spokane", "wa"): "America/Los_Angeles",
    ("portland", "or"): "America/Los_Angeles",
    ("salem", "or"): "America/Los_Angeles",
    ("eugene", "or"): "America/Los_Angeles",
    ("las vegas", "nv"): "America/Los_Angeles",
    ("reno", "nv"): "America/Los_Angeles",

    # Alaska and Hawaii
    ("anchorage", "ak"): "America/Anchorage",
    ("juneau", "ak"): "America/Anchorage",
    ("fairbanks", "ak"): "America/Anchorage",
    ("honolulu", "hi"): "Pacific/Honolulu",
}

def get_timezone_for_city(city: str, state: str) -> str:
    """Get the timezone for a given US city and state.

    Args:
        city (str): The name of the city
        state (str): The state abbreviation (e.g., 'NY', 'CA') or full name (e.g., 'New York')

    Returns:
        str: The IANA timezone identifier, or None if not found
    """
    # Normalize inputs
    city_normalized = city.lower().strip()
    state_normalized = normalize_state(state)

    # Look up in the mapping
    return US_CITY_TIMEZONES.get((city_normalized, state_normalized))


def normalize_state(state: str) -> str:
    """Normalize state input to 2-letter abbreviation.

    Args:
        state (str): Either a state abbreviation or full name

    Returns:
        str: The 2-letter state abbreviation in lowercase
    """
    state_map = {
        # Abbreviations (already normalized)
        "al": "al", "ak": "ak", "az": "az", "ar": "ar", "ca": "ca",
        "co": "co", "ct": "ct", "de": "de", "fl": "fl", "ga": "ga",
        "hi": "hi", "id": "id", "il": "il", "in": "in", "ia": "ia",
        "ks": "ks", "ky": "ky", "la": "la", "me": "me", "md": "md",
        "ma": "ma", "mi": "mi", "mn": "mn", "ms": "ms", "mo": "mo",
        "mt": "mt", "ne": "ne", "nv": "nv", "nh": "nh", "nj": "nj",
        "nm": "nm", "ny": "ny", "nc": "nc", "nd": "nd", "oh": "oh",
        "ok": "ok", "or": "or", "pa": "pa", "ri": "ri", "sc": "sc",
        "sd": "sd", "tn": "tn", "tx": "tx", "ut": "ut", "vt": "vt",
        "va": "va", "wa": "wa", "wv": "wv", "wi": "wi", "wy": "wy",
        "dc": "dc",
        # Full names to abbreviations
        "alabama": "al", "alaska": "ak", "arizona": "az", "arkansas": "ar",
        "california": "ca", "colorado": "co", "connecticut": "ct", "delaware": "de",
        "florida": "fl", "georgia": "ga", "hawaii": "hi", "idaho": "id",
        "illinois": "il", "indiana": "in", "iowa": "ia", "kansas": "ks",
        "kentucky": "ky", "louisiana": "la", "maine": "me", "maryland": "md",
        "massachusetts": "ma", "michigan": "mi", "minnesota": "mn", "mississippi": "ms",
        "missouri": "mo", "montana": "mt", "nebraska": "ne", "nevada": "nv",
        "new hampshire": "nh", "new jersey": "nj", "new mexico": "nm", "new york": "ny",
        "north carolina": "nc", "north dakota": "nd", "ohio": "oh", "oklahoma": "ok",
        "oregon": "or", "pennsylvania": "pa", "rhode island": "ri", "south carolina": "sc",
        "south dakota": "sd", "tennessee": "tn", "texas": "tx", "utah": "ut",
        "vermont": "vt", "virginia": "va", "washington": "wa", "west virginia": "wv",
        "wisconsin": "wi", "wyoming": "wy", "district of columbia": "dc",
    }

    return state_map.get(state.lower().strip(), state.lower().strip())
