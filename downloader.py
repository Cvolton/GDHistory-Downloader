import utils
import special_tasks
import sys

if "--special" in sys.argv:
	sys.argv.remove("--special")
	if "id_range" in sys.argv:
		sys.argv.remove("id_range")
		special_tasks.get_id_range_task(int(sys.argv[1]), int(sys.argv[2]))
	if "find_cutoffs" in sys.argv:
		sys.argv.remove("find_cutoffs")
		special_tasks.find_cutoffs_for_today()
	if "rated_sheet" in sys.argv:
		sys.argv.remove("rated_sheet")
		special_tasks.generate_rated_sheet()
	if "mod_sheet" in sys.argv:
		sys.argv.remove("mod_sheet")
		special_tasks.generate_mod_sheet()
	if "user_sheet" in sys.argv:
		sys.argv.remove("user_sheet")
		special_tasks.generate_leaderboard_sheet()
	if "lists_mega_response" in sys.argv:
		sys.argv.remove("lists_mega_response")
		special_tasks.generate_lists_megaresponse()
	if "udid_scrape" in sys.argv:
		sys.argv.remove("udid_scrape")
		special_tasks.find_valid_udids()
	if "new_comments" in sys.argv:
		sys.argv.remove("new_comments")
		special_tasks.find_recent_comments()
	if "new_account_comments" in sys.argv:
		sys.argv.remove("new_account_comments")
		special_tasks.find_recent_account_comments()
	if "cache_entire_get_type" in sys.argv:
		sys.argv.remove("cache_entire_get_type")
		special_tasks.cache_entire_get_type(int(sys.argv[1]))
	if "cache_dailies" in sys.argv:
		sys.argv.remove("cache_dailies")
		special_tasks.cache_dailies()

else:
	for arg in sys.argv[1:]:
		utils.process_task_group(arg)

print("Done")