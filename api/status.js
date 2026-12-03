const { handleStatus } = require('../lib/handlers');
const defaultProductKey = require('../lib/default-product');

module.exports = (req, res) => handleStatus(req, res, { defaultProductKey });
