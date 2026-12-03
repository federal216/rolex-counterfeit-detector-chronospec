const { handleVerifyPayment } = require('../lib/handlers');
const defaultProductKey = require('../lib/default-product');

module.exports = (req, res) => handleVerifyPayment(req, res, { defaultProductKey });
