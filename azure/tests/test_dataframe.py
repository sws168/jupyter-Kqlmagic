#-------------------------------------------------------------------------
# Copyright (c) Microsoft Corporation. All rights reserved.
# Licensed under the MIT License. See License.txt in the project root for
# license information.
#--------------------------------------------------------------------------

import pytest

from Kqlmagic.kql_proxy import KqlTableResponse
from Kqlmagic.kql_response import KqlResponseTable


def test_timespan_preserves_fractional_seconds_with_days():
    pandas = pytest.importorskip("pandas")
    table = KqlResponseTable(0, {
        "Columns": [{"ColumnName": "delta", "ColumnType": "timespan"}],
        "Rows": [["1.00:00:00.3272427"], ["1.00:00:00"], ["00:00:00.3272427"], [None]],
    })

    delta = KqlTableResponse(table, {}).to_dataframe()["delta"]

    assert delta[0] == pandas.Timedelta(days=1, nanoseconds=327242700)
    assert delta[1] == pandas.Timedelta(days=1)
    assert delta[2] == pandas.Timedelta(nanoseconds=327242700)
    assert pandas.isna(delta[3])
