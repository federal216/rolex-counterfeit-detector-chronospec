const { handleDeliverPdf } = require('../lib/handlers');
const defaultProductKey = require('../lib/default-product');

module.exports = (req, res) => handleDeliverPdf(req, res, { defaultProductKey });
