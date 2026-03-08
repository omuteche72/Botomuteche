import aiohttp
import asyncio
import pycountry
import certifi
import ssl


async def get_bin_details(cc):
    fbin = cc[:6]  # Extract the first 6 digits of the card number

    async def fetch_bin_info_from_api(fbin):
        url = f"https://lookup.binlist.net/{fbin}"
        headers = {
            "Accept-Version": "3"
        }
        try:
            ssl_context = ssl.create_default_context(cafile=certifi.where())
            timeout = aiohttp.ClientTimeout(total=10)
            async with aiohttp.ClientSession() as session:
                async with session.get(url, headers=headers, ssl=ssl_context, timeout=timeout) as response:
                    if response.status == 200:
                        data = await response.json()
                        return data
                    else:
                        print(f"Failed to fetch data. Status code: {response.status}")
        except Exception as e:
            print(f"Error fetching BIN details from API: {e}")
        return None

    try:
        # Fetch BIN details from API
        bin_info = await fetch_bin_info_from_api(fbin)

        if not bin_info:
            return "N/A", "N/A", "N/A", "N/A", "N/A", "N/A", "N/A"

        # Extract details from the API response (binlist.net format)
        scheme = bin_info.get("scheme", "N/A").upper()
        card_type = bin_info.get("type", "N/A").upper()
        level = bin_info.get("brand", "N/A").upper()
        
        # Get bank info
        bank_data = bin_info.get("bank", {})
        bank = bank_data.get("name", "N/A").upper() if bank_data else "N/A"
        
        # Get country info
        country_data = bin_info.get("country", {})
        country_code = country_data.get("alpha2", "N/A").upper()
        country_name = country_data.get("name", "N/A")
        flag = country_data.get("emoji", "N/A")
        currency = "N/A"

        # Get currency using pycountry
        if country_code != "N/A":
            try:
                country = pycountry.countries.get(alpha_2=country_code)
                if country:
                    country_name = country.name
                    # Try to get currency by alpha_2 first
                    for curr in pycountry.currencies:
                        if hasattr(curr, 'alpha_2') and curr.alpha_2 == country_code:
                            currency = curr.alpha_3
                            break
                        # Also try alpha_3 if available
                        elif hasattr(curr, 'alpha_3'):
                            try:
                                if hasattr(curr, 'alpha_2') and curr.alpha_2 is None:
                                    curr_country = pycountry.countries.get(alpha_3=curr.alpha_3)
                                    if curr_country and curr_country.alpha_2 == country_code:
                                        currency = curr.alpha_3
                                        break
                            except:
                                pass
                    # Fallback: try using country numeric code
                    if currency == "N/A" and hasattr(country, 'numeric'):
                        try:
                            currency_obj = pycountry.currencies.get(numeric=country.numeric.zfill(3))
                            if currency_obj:
                                currency = currency_obj.alpha_3
                        except:
                            pass
            except Exception as e:
                print(f"Error getting currency: {e}")

        return scheme, card_type, level, bank, country_name, flag, currency

    except Exception as e:
        print(f"Error processing BIN details: {e}")
        return "N/A", "N/A", "N/A", "N/A", "N/A", "N/A", "N/A"


async def main():
    cc = "5241051234567890"  # Sample card number
    brand, card_type, level, bank, country_name, flag, currency = await get_bin_details(cc)
    print(f"Brand: {brand}")
    print(f"Type: {card_type}")
    print(f"Level: {level}")
    print(f"Bank: {bank}")
    print(f"Country: {country_name}")
    print(f"Flag: {flag}")
    print(f"Currency: {currency}")

if __name__ == "__main__":
    asyncio.run(main())

