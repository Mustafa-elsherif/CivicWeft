import unittest
import sys
from pathlib import Path
from mcp import ClientSession, StdioServerParameters
from mcp.client.stdio import stdio_client
from civic.series import trend


class TestTools(unittest.IsolatedAsyncioTestCase):
    def test_no_bridge(self):
        r=trend('TUN','internet',2021,2024)
        self.assertEqual(r['annual_changes'],[])
        self.assertEqual(r['missing'],[2022,2023])

    async def test_calls(self):
        params=StdioServerParameters(command=sys.executable,args=[str(Path('server.py').resolve())])
        async with stdio_client(params) as (reader,writer):
            async with ClientSession(reader,writer) as client:
                await client.initialize()
                tools=(await client.list_tools()).tools
                cases={'catalog':{},'ask_indicator':dict(question='الكهرباء في مصر 2020'),
                       'compare':dict(countries=['EGY','KEN'],metric='water',years=[2015]),
                       'series':dict(country='MAR',metric='internet')}
                self.assertEqual(set(cases),{t.name for t in tools})
                self.assertTrue(all(t.annotations.readOnlyHint for t in tools))
                for name,args in cases.items():
                    self.assertFalse((await client.call_tool(name,args)).isError)
                self.assertTrue((await client.call_tool('series',dict(country='EGY',metric='unknown'))).isError)
