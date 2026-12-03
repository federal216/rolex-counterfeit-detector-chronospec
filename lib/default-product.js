const { PRODUCTS } = require('./products');

const configuredKey = String(process.env.DEFAULT_PRODUCT_KEY || process.env.PRODUCT_KEY || 'chronospec')
  .trim()
  .toLowerCase();

module.exports = Object.prototype.hasOwnProperty.call(PRODUCTS, configuredKey)
  ? configuredKey
  : 'chronospec';
