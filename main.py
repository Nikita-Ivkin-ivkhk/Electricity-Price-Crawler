from period_alghoritms import PeriodAlghoritms
from loki_exporter import push_to_loki

def main():
    periodAlghoritms = PeriodAlghoritms()

    periods = periodAlghoritms.get_cheap_periods()
    if len(periods) > 0:
        return periods
    
    periods = periodAlghoritms.get_green_prices()
    if len(periods) > 0:
        return periods
    
    periods = periodAlghoritms.get_yellow_prices()
    if len(periods) > 0:
        return periods
    
    return None


if __name__ == "__main__":
    push_to_loki(main())