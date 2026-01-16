import time
from tracker.activity_tracker import ActivityTracker
from tracker.aggregator import ActivityAggregator
from storage.sqlite_store import SQLiteStore
from phase2.summarization_pipeline import summarize_activity

POLL_INTERVAL_SECONDS = 1.0

def main():
    print("Desktop Agent started (Phase 2 – Day 1)\n")

    tracker = ActivityTracker()
    aggregator = ActivityAggregator()
    store = SQLiteStore()

    try:
        while True:
            finished_session = tracker.poll()

            if finished_session:
                finished_activity = aggregator.process_session(finished_session)

                if finished_activity:
                    # Phase 1 persistence
                    store.save_activity(finished_activity)

                    # Phase 2 knowledge extraction
                    knowledge = summarize_activity(finished_activity)
                    if knowledge:
                        store.save_knowledge(knowledge)

            time.sleep(POLL_INTERVAL_SECONDS)

    except KeyboardInterrupt:
        final_activity = aggregator.flush()

        if final_activity:
            store.save_activity(final_activity)

            knowledge = summarize_activity(final_activity)
            if knowledge:
                store.save_knowledge(knowledge)

        store.close()
        print("\nAgent stopped safely.")

if __name__ == "__main__":
    main()
