const { handleWhopWebhook } = require('../../lib/handlers');
const defaultProductKey = require('../../lib/default-product');

const handler = (req, res) => handleWhopWebhook(req, res, { defaultProductKey });
handler.config = { api: { bodyParser: false } };

module.exports = handler;
module.exports.config = { api: { bodyParser: false } };
