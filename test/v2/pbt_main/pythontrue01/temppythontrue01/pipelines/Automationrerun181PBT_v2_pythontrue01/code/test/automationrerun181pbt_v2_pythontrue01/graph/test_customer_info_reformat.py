from pyspark.sql import *
from pyspark.sql.functions import *
from pyspark.sql.types import *
from argparse import Namespace
from prophecy.test import BaseTestCase
from prophecy.test.utils import *
from automationrerun181pbt_v2_pythontrue01.graph.customer_info_reformat import *
from automationrerun181pbt_v2_pythontrue01.config.ConfigStore import *


class customer_info_reformatTest(BaseTestCase):

    def test_unit_test_(self):
        dfIn0 = createDfFromResourceFiles(
            self.spark,
            'test/resources/data/automationrerun181pbt_v2_pythontrue01/graph/customer_info_reformat/in0/schema.json',
            'test/resources/data/automationrerun181pbt_v2_pythontrue01/graph/customer_info_reformat/in0/data/test_unit_test_.json',
            'in0'
        )
        dfOut = createDfFromResourceFiles(
            self.spark,
            'test/resources/data/automationrerun181pbt_v2_pythontrue01/graph/customer_info_reformat/out/schema.json',
            'test/resources/data/automationrerun181pbt_v2_pythontrue01/graph/customer_info_reformat/out/data/test_unit_test_.json',
            'out'
        )
        dfOutComputed = customer_info_reformat(self.spark, dfIn0)
        assertDFEquals(
            dfOut.select("phone", "email", "customer_id", "first_name", "last_name"),
            dfOutComputed.select("phone", "email", "customer_id", "first_name", "last_name"),
            self.maxUnequalRowsToShow
        )

    def setUp(self):
        BaseTestCase.setUp(self)
        import os
        fabricName = os.environ['FABRIC_NAME']
        Utils.initializeFromArgs(
            self.spark,
            Namespace(
              file = f"configs/resources/automationrerun181pbt_v2_pythontrue01/{fabricName}.json",
              config = None,
              overrideJson = None,
              defaultConfFile = None
            )
        )
