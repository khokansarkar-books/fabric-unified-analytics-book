import logging
import fabric.functions as fn

udf = fn.UserDataFunctions()

@udf.function()
def suggested_price(unit_cost: float, target_margin_pct: float) -> float:
    """Shelf price that achieves the target gross margin on a unit cost."""
    if not 0 <= target_margin_pct < 100:
        raise ValueError("target_margin_pct must be at least 0 and below 100")
    price = unit_cost / (1 - target_margin_pct / 100)
    logging.info("Priced cost %s at margin %s%%", unit_cost, target_margin_pct)
    return round(price, 2)
