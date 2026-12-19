"""Run from repository root after installing requirements: python -m unittest discover -s tests."""
import unittest
from unittest.mock import patch, MagicMock
import prediction_helper

class PredictionRoutingTests(unittest.TestCase):
    @patch('prediction_helper.preprocess_input')
    @patch('prediction_helper.model_young')
    @patch('prediction_helper.model_rest')
    def test_age_25_uses_young_model(self, rest, young, preprocess):
        young.predict.return_value = [123]
        self.assertEqual(prediction_helper.predict({'Age': 25}), 123)
        young.predict.assert_called_once_with(preprocess.return_value)
        rest.predict.assert_not_called()

    @patch('prediction_helper.preprocess_input')
    @patch('prediction_helper.model_young')
    @patch('prediction_helper.model_rest')
    def test_age_26_uses_rest_model(self, rest, young, preprocess):
        rest.predict.return_value = [234]
        self.assertEqual(prediction_helper.predict({'Age': 26}), 234)
        rest.predict.assert_called_once_with(preprocess.return_value)
        young.predict.assert_not_called()

if __name__ == '__main__':
    unittest.main()
