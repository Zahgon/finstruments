import unittest

from finstruments.common.enum import Currency
from finstruments.instrument.common.currency_pair import CurrencyPair
from finstruments.instrument.cryptocurrency import Cryptocurrency


class CryptocurrencyInstrumentTest(unittest.TestCase):
    def test_cryptocurrency_instrument(self):
        btc = Cryptocurrency(
            ticker="BTC", full_name="Bitcoin", network="Bitcoin", contract_address=None
        )
        btc_usd = CurrencyPair(
            base_currency=btc,
            quote_currency=Currency.USD,
        )

        self.assertEqual(str(btc_usd), "BTC/USD")
