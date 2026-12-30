from logseq_analyzer.io.cache import Cache
from logseq_analyzer.io.report_writer import ReportWriter

def main():
    cache = Cache()
    cachedb = cache.cache
    for key, values in cachedb.items():
        print(f"\n{key}")
        print(f"\tValue type: {type(values)} ({len(values)})")
        if isinstance(values, dict):
            for key2, value in values.items():
                if isinstance(value, float):
                    continue
                print(f"\t\t{key2} ({len(value)})")


if __name__ == "__main__":
    main()
