import json
import requests

cookies = {
       'localTvSlug': 'wcbs',
    'pplus_timezone': 'Africa%2FAlgiers',
    'OptanonAlertBoxClosed': '2026-11-01T12:47:22.688Z',
    '_gcl_au': '1.1.644354130.1793537243',
    '_fbp': 'fb.1.1793537243718.494316761337355373',
    '_swb': 'd8868f0f-4956-46ec-817b-2042c19cf67b',
    '_ketch_consent_v1_': 'eyJlc3NlbnRpYWxfc2VydmljZXMiOnsic3RhdHVzIjoiZ3JhbnRlZCIsImNhbm9uaWNhbFB1cnBvc2VzIjpbImVzc2VudGlhbF9zZXJ2aWNlcyJdfSwiYW5hbHl0aWNzIjp7InN0YXR1cyI6ImdyYW50ZWQiLCJjYW5vbmljYWxQdXJwb3NlcyI6WyJhbmFseXRpY3MiXX0sImZ1bmN0aW9uYWwiOnsic3RhdHVzIjoiZ3JhbnRlZCIsImNhbm9uaWNhbFB1cnBvc2VzIjpbInByb2RfZW5oYW5jZW1lbnQiLCJwZXJzb25hbGl6YXRpb24iXX0sInRhcmdldGVkX2FkdmVydGlzaW5nIjp7InN0YXR1cyI6ImdyYW50ZWQiLCJjYW5vbmljYWxQdXJwb3NlcyI6WyJiZWhhdmlvcmFsX2FkdmVydGlzaW5nIl19LCJzb2NpYWxfbWVkaWEiOnsic3RhdHVzIjoiZ3JhbnRlZCIsImNhbm9uaWNhbFB1cnBvc2VzIjpbImJlaGF2aW9yYWxfYWR2ZXJ0aXNpbmciXX19',
    'tc': '1',
    'usprivacy': '1YNN',
    'us_privacy': '1YNN',
    '_twpid': 'tw.1793662358466.443982728456578361',
    '_pin_unauth': 'dWlkPVlqYzBZV1V6TW1ZdE16UTVaQzAwWVRJMUxUZzVaVGN0TVdZMk5qQTJNRGxpTTJJMw',
    '_scor_uid': 'bfcc9a78d1a74ba298274a89800c9c44',
    '_pxvid': 'b24f090c-d715-11f1-a1c8-8c5ed7bc0513',
    '__pxvid': 'b2878b57-d715-11f1-abd9-0e7280d394fb',
    'pplus_device_id': 'b4b2b90a-4d1c-48c1-b278-730a4997481b',
    'ovvuid': 'dcb04554-89e6-4acd-830b-3955b4147f57',
    'kndctr_10D31225525FF5790A490D4D_AdobeOrg_identity': 'CiY4NjYxNDYxMTA5OTUzNzgzOTM5Nzc2MjE1MTM2NjU3MTUwMDE4N1IRCK61oLyZNBgBKgRJUkwxMAPwAeXy%2D92eNA%3D%3D',
    'irclickid': 'undefined',
    'optanonConsentValues': '{"kidsFlag":"true","_optanonConsentPerformance":"1","_optanonConsentFunctional":"1","_optanonConsentMarketing":"1","_optanonConsentSocial":"1"}',
    'AMCVS_10D31225525FF5790A490D4D%40AdobeOrg': '1',
    's_cc': 'true',
    '_clck': '1us7p9o%5E2%5Egb9%5E0%5E2496',
    'OptanonConsent': 'isGpcEnabled=0&datestamp=Wed+Nov+18+2026+23%3A03%3A45+GMT%2B0100+(Central+European+Standard+Time)&version=202601.2.0&browserGpcFlag=0&isIABGlobal=false&identifierType=null&hosts=&landingPath=NotLandingPage&GPPCookiesCount=1&gppSid=7&groups=1%3A1%2C5%3A1%2C4%3A1%2C2%3A1%2C3%3A1&AwaitingReconsent=false&genVendors=V20%3A0%2CV16%3A0%2CV21%3A0%2C&geolocation=DZ%3B09&consentId=4bc673d91e5b6864d2c98b212a3a4d6a384626aa71f25d8fdd86722399adf383&isAnonUser=0',
    '_clsk': '9j6clf%5E1795039428912%5E4%5E0%5Ef.clarity.ms%2Fcollect',
    'PP_LOCALE': 'en-us',
    'CBS_ADV_VAL': 'b',
    'CBS_ADV_SUBSES_VAL': '2',
    'dmaInfo': '501',
    'first_page_today': 'false',
    'ET_CID': 'undefined',
    'mid': 'undefined',
    'j': 'undefined',
    'sfmc_sub': 'undefined',
    'l': 'undefined',
    'u': 'undefined',
    'jb': 'undefined',
    'kndctr_10D31225525FF5790A490D4D_AdobeOrg_cluster': 'va6',
    'pxcts': 'ZzLegullpJA9YfB5zGIMof9N37wQQTLnJ1MxzQTvc9g=:QGoz8wge7O4VqQWfb6XfIXlklbmGMkmGWDSZ/7YD7aMLjVf7gN6RT0SYmr8OV0yb-v2uPpcX1iUL3ThaiZy2PzfKC/dVlxjgCFiKRgqehASVqHjgXCay4I2lR3OE4/YGuvs1TART2nZ-vR2PqumpiAmufqq/SlvPKpSz6u4A6PYi2FHn831qzFRfeXRVg45n',
    '_derived_epik': 'dj0yJnU9ZVVCQUNjLU1KaTlDcjk3c0xYTUppYmZ0QVRUdUZmV2Qmbj1POFpaWDBWaFVvTm9CblU1NWIxck9BJm09MTAmdD1BQUFBQUdyLUtYVSZybT0xMCZydD1BQUFBQUdyLUtYVSZzcD0x',
    'CBS_PID': 'dada96e6-1b87-494c-a542-d54b090c95dc',
    'CBS_U': 'ge:1|gr:7',
    'CBS_ST': 'SUBSCRIBER',
    'CBS_RR': 'US',
    'WcoSMza': '4dd7b68b08534556942a590e647fb641.ea303a1a32181c56f336f535360c5ec508a80aadd9d8b7cc026b90848160d7638d6c7027d0a946162c2d943a972cd2233040dd7565782a4b4698228fca71eae5fb5b26cf39aaf1df6bc2e95003fa06b9193eb612637c448d5b0e4e203d7890fb170c7c6c188df9cc3545eab1b0efdaccfd514afc8cc56623f862644cdef916cb3f70351d10006c1e6bc3bb62a8e3da24a5ed5a20ed96772d475b096b6a38ca2f49f10a7b5971b1a83a12868240fdf939115d01359e6d69c9641ec0459b9c799969f165cf646be6c5cb786cdb57125e285d31d9ae9d89dbee8892e68820441735d2.0x502dfcdce2f7005547cb4c3e4de64691b7f5a6de3c13d78e1cc133bfaa79dd34',
    'tn_vw': '1707',
    '_swb_consent_': 'eyJjb2xsZWN0ZWRBdCI6MTc5MzY2MjM1NywiY29udHJvbGxlckNvZGUiOiIiLCJlbnZpcm9ubWVudENvZGUiOiJwcm9kdWN0aW9uIiwiaGFzVW5yZWNvcmRlZE9wdEluQ29uc2VudCI6ZmFsc2UsImlkZW50aXRpZXMiOnsicGFyYW1vdW50X3ByaXZhY3lfaWQiOiI0YmM2NzNkOTFlNWI2ODY0ZDJjOThiMjEyYTNhNGQ2YTM4NDYyNmFhNzFmMjVkOGZkZDg2NzIyMzk5YWRmMzgzIiwic3diX3BhcmFtb3VudF9wbHVzX3dlYiI6ImQ4ODY4ZjBmLTQ5NTYtNDZlYy04MTdiLTIwNDJjMTljZjY3YiJ9LCJpbnRlcmFjdGl2ZSI6dHJ1ZSwianVyaXNkaWN0aW9uQ29kZSI6InVzX2dlbmVyYWwiLCJwcm9wZXJ0eUNvZGUiOiJwYXJhbW91bnRfcGx1c193ZWIiLCJwdXJwb3NlcyI6eyJhbmFseXRpY3MiOnsiYWxsb3dlZCI6InRydWUiLCJsZWdhbEJhc2lzQ29kZSI6ImNvbnNlbnRfb3B0b3V0In0sImVzc2VudGlhbF9zZXJ2aWNlcyI6eyJhbGxvd2VkIjoidHJ1ZSIsImxlZ2FsQmFzaXNDb2RlIjoiZGlzY2xvc3VyZSJ9LCJmdW5jdGlvbmFsIjp7ImFsbG93ZWQiOiJ0cnVlIiwibGVnYWxCYXNpc0NvZGUiOiJjb25zZW50X29wdG91dCJ9LCJzb2NpYWxfbWVkaWEiOnsiYWxsb3dlZCI6InRydWUiLCJsZWdhbEJhc2lzQ29kZSI6ImNvbnNlbnRfb3B0b3V0In0sInRhcmdldGVkX2FkdmVydGlzaW5nIjp7ImFsbG93ZWQiOiJ0cnVlIiwibGVnYWxCYXNpc0NvZGUiOiJjb25zZW50X29wdG91dCJ9fSwic2V0Q29uc2VudFJlcXVpcmVkIjpmYWxzZSwiY2FjaGVkQXQiOjE3OTUwNDE2Njd9',
    'pin_switch': '0',
    'app_launch_count': '2',
    'app_launch_date': '2026-11-18T22%3A41%3A07Z',
    'app_last_launch_date': '2026-11-16T12%3A33%3A40Z',
    'app_launch_session': '1',
    'cbsiaa': '67147462',
    'CBS_COM': 'NTNEQ0M1RjkzQjY2RDc3QTNENjdGODJGNUYwODNCNjVDREE1M0UyQ0ZBQTREOTI5QkYyNTJCQ0U4MkU4MjFFQjoxODI2NTc3NjY4MDkxOmVmZWFmYTczMTk5MzViYmE1YzEyZmMzYmVmOWE3NTgxOjMuMDo0NDczMzIwMw',
    'AMCV_10D31225525FF5790A490D4D%40AdobeOrg': '1585540135%7CMCMID%7C86614611099537839397762151366571500187%7CMCAAMLH-1795646468%7C6%7CMCAAMB-1795646468%7CRKhpRz8krg2tLO6pguXWp5olkAcUniQYPHaMWWgdJ3xzPWQmdj0y%7CMCOPTOUT-1795048868s%7CNONE%7CvVersion%7C4.4.0%7CMCCIDH%7C1984481108',
    'CBS_DEVICEID': '86614611099537839397762151366571500187',
    's_sq': '%5B%5BB%5D%5D',
    'prevPageType': 'live-tv',
    'utag_main': 'v_id:01a083adbe57001c0b28d9a5e3ae0506f00350670086e$_sn:41$_se:22$_ss:0$_st:1795043475260$vapi_domain:paramountplus.com$ses_id:1795041574588%3Bexp-session$_pn:5%3Bexp-session$_prevpage:%2Flive-tv%2F%3Bexp-1795045275300',
    'IR_PI': 'ab569018-22b8-43d5-b571-a55e50c662fb%7C1795128075554',
    'IR_3065': '1795041675557%7C0%7C1795041675557%7C%7C',
    '_rdt_uuid': '1793662358478.1c121d41-0060-4567-bf0d-f07cb09de5d2',
    '_uetsid': 'e6fa3110e2da11f18ad90759deba98f7',
    '_uetvid': '6277d940d5f211f18169815a2d7273ef',
    'CBS_CP': '0',
    'ab.storage.deviceId.8cb8412e-2475-416f-b1df-c03199764b1f': '%7B%22g%22%3A%22e844dd22-c6f1-7a3f-6fa3-12a1c921628a%22%2C%22c%22%3A1795041688061%2C%22l%22%3A1795041688061%7D',
    'ab.storage.sessionId.8cb8412e-2475-416f-b1df-c03199764b1f': '%7B%22g%22%3A%22e3d784f4-a58a-4866-3a7f-64fbe8bcee47%22%2C%22e%22%3A1795043537355%2C%22c%22%3A1795041737356%2C%22l%22%3A1795041737356%7D',
    '_twsid': '1795041574854-43185230.8.1795041762289',
    'graph': '%7B%22sv_campaign%22%3A%7B%22ftag%22%3Anull%2C%22siteID%22%3Anull%2C%22clickID%22%3Anull%2C%22subID1%22%3Anull%2C%22subID2%22%3Anull%2C%22subID3%22%3Anull%2C%22cbsClick%22%3Anull%2C%22sharedID%22%3Anull%2C%22promo%22%3Anull%2C%22cbscidmt%22%3Anull%2C%22contentID%22%3A%22860b3c5a-f275-4caf-9f44-a6cff600ff75%22%7D%2C%22cookiePath%22%3A%22%5C%2F%22%7D',
    'CBS_ATTB': 'sl:g|ts:2026-11-18T22:43:45.271Z',
}

headers = {
    'accept': 'text/html,application/xhtml+xml,application/xml;q=0.9,image/jxl,image/avif,image/webp,image/apng,*/*;q=0.8,application/signed-exchange;v=b3;q=0.7',
    'accept-language': 'en-US,en;q=0.9,ar;q=0.8,fr;q=0.7',
    'cache-control': 'max-age=0',
    'priority': 'u=0, i',
    'sec-ch-ua': '"Chromium";v="158", "Not.A/Brand";v="24", "Google Chrome";v="158"',
    'sec-ch-ua-mobile': '?0',
    'sec-ch-ua-platform': '"Windows"',
    'sec-ch-viewport-width': '1708',
    'sec-fetch-dest': 'document',
    'sec-fetch-mode': 'navigate',
    'sec-fetch-site': 'none',
    'sec-fetch-user': '?1',
    'upgrade-insecure-requests': '1',
    'user-agent': 'Mozilla/5.0 (Windows NT 10.0; Win64; x64) AppleWebKit/537.36 (KHTML, like Gecko) Chrome/158.0.0.0 Safari/537.36',
    'cookie': 'localTvSlug=wcbs; pplus_timezone=Africa%2FAlgiers; OptanonAlertBoxClosed=2026-11-01T12:47:22.688Z; _gcl_au=1.1.644354130.1793537243; _fbp=fb.1.1793537243718.494316761337355373; _swb=d8868f0f-4956-46ec-817b-2042c19cf67b; _ketch_consent_v1_=eyJlc3NlbnRpYWxfc2VydmljZXMiOnsic3RhdHVzIjoiZ3JhbnRlZCIsImNhbm9uaWNhbFB1cnBvc2VzIjpbImVzc2VudGlhbF9zZXJ2aWNlcyJdfSwiYW5hbHl0aWNzIjp7InN0YXR1cyI6ImdyYW50ZWQiLCJjYW5vbmljYWxQdXJwb3NlcyI6WyJhbmFseXRpY3MiXX0sImZ1bmN0aW9uYWwiOnsic3RhdHVzIjoiZ3JhbnRlZCIsImNhbm9uaWNhbFB1cnBvc2VzIjpbInByb2RfZW5oYW5jZW1lbnQiLCJwZXJzb25hbGl6YXRpb24iXX0sInRhcmdldGVkX2FkdmVydGlzaW5nIjp7InN0YXR1cyI6ImdyYW50ZWQiLCJjYW5vbmljYWxQdXJwb3NlcyI6WyJiZWhhdmlvcmFsX2FkdmVydGlzaW5nIl19LCJzb2NpYWxfbWVkaWEiOnsic3RhdHVzIjoiZ3JhbnRlZCIsImNhbm9uaWNhbFB1cnBvc2VzIjpbImJlaGF2aW9yYWxfYWR2ZXJ0aXNpbmciXX19; tc=1; usprivacy=1YNN; us_privacy=1YNN; _twpid=tw.1793662358466.443982728456578361; _pin_unauth=dWlkPVlqYzBZV1V6TW1ZdE16UTVaQzAwWVRJMUxUZzVaVGN0TVdZMk5qQTJNRGxpTTJJMw; _scor_uid=bfcc9a78d1a74ba298274a89800c9c44; _pxvid=b24f090c-d715-11f1-a1c8-8c5ed7bc0513; __pxvid=b2878b57-d715-11f1-abd9-0e7280d394fb; pplus_device_id=b4b2b90a-4d1c-48c1-b278-730a4997481b; ovvuid=dcb04554-89e6-4acd-830b-3955b4147f57; kndctr_10D31225525FF5790A490D4D_AdobeOrg_identity=CiY4NjYxNDYxMTA5OTUzNzgzOTM5Nzc2MjE1MTM2NjU3MTUwMDE4N1IRCK61oLyZNBgBKgRJUkwxMAPwAeXy%2D92eNA%3D%3D; irclickid=undefined; optanonConsentValues={"kidsFlag":"true","_optanonConsentPerformance":"1","_optanonConsentFunctional":"1","_optanonConsentMarketing":"1","_optanonConsentSocial":"1"}; AMCVS_10D31225525FF5790A490D4D%40AdobeOrg=1; s_cc=true; _clck=1us7p9o%5E2%5Egb9%5E0%5E2496; OptanonConsent=isGpcEnabled=0&datestamp=Wed+Nov+18+2026+23%3A03%3A45+GMT%2B0100+(Central+European+Standard+Time)&version=202601.2.0&browserGpcFlag=0&isIABGlobal=false&identifierType=null&hosts=&landingPath=NotLandingPage&GPPCookiesCount=1&gppSid=7&groups=1%3A1%2C5%3A1%2C4%3A1%2C2%3A1%2C3%3A1&AwaitingReconsent=false&genVendors=V20%3A0%2CV16%3A0%2CV21%3A0%2C&geolocation=DZ%3B09&consentId=4bc673d91e5b6864d2c98b212a3a4d6a384626aa71f25d8fdd86722399adf383&isAnonUser=0; _clsk=9j6clf%5E1795039428912%5E4%5E0%5Ef.clarity.ms%2Fcollect; PP_LOCALE=en-us; CBS_ADV_VAL=b; CBS_ADV_SUBSES_VAL=2; dmaInfo=501; first_page_today=false; ET_CID=undefined; mid=undefined; j=undefined; sfmc_sub=undefined; l=undefined; u=undefined; jb=undefined; kndctr_10D31225525FF5790A490D4D_AdobeOrg_cluster=va6; pxcts=ZzLegullpJA9YfB5zGIMof9N37wQQTLnJ1MxzQTvc9g=:QGoz8wge7O4VqQWfb6XfIXlklbmGMkmGWDSZ/7YD7aMLjVf7gN6RT0SYmr8OV0yb-v2uPpcX1iUL3ThaiZy2PzfKC/dVlxjgCFiKRgqehASVqHjgXCay4I2lR3OE4/YGuvs1TART2nZ-vR2PqumpiAmufqq/SlvPKpSz6u4A6PYi2FHn831qzFRfeXRVg45n; _derived_epik=dj0yJnU9ZVVCQUNjLU1KaTlDcjk3c0xYTUppYmZ0QVRUdUZmV2Qmbj1POFpaWDBWaFVvTm9CblU1NWIxck9BJm09MTAmdD1BQUFBQUdyLUtYVSZybT0xMCZydD1BQUFBQUdyLUtYVSZzcD0x; CBS_PID=dada96e6-1b87-494c-a542-d54b090c95dc; CBS_U=ge:1|gr:7; CBS_ST=SUBSCRIBER; CBS_RR=US; WcoSMza=4dd7b68b08534556942a590e647fb641.ea303a1a32181c56f336f535360c5ec508a80aadd9d8b7cc026b90848160d7638d6c7027d0a946162c2d943a972cd2233040dd7565782a4b4698228fca71eae5fb5b26cf39aaf1df6bc2e95003fa06b9193eb612637c448d5b0e4e203d7890fb170c7c6c188df9cc3545eab1b0efdaccfd514afc8cc56623f862644cdef916cb3f70351d10006c1e6bc3bb62a8e3da24a5ed5a20ed96772d475b096b6a38ca2f49f10a7b5971b1a83a12868240fdf939115d01359e6d69c9641ec0459b9c799969f165cf646be6c5cb786cdb57125e285d31d9ae9d89dbee8892e68820441735d2.0x502dfcdce2f7005547cb4c3e4de64691b7f5a6de3c13d78e1cc133bfaa79dd34; tn_vw=1707; _swb_consent_=eyJjb2xsZWN0ZWRBdCI6MTc5MzY2MjM1NywiY29udHJvbGxlckNvZGUiOiIiLCJlbnZpcm9ubWVudENvZGUiOiJwcm9kdWN0aW9uIiwiaGFzVW5yZWNvcmRlZE9wdEluQ29uc2VudCI6ZmFsc2UsImlkZW50aXRpZXMiOnsicGFyYW1vdW50X3ByaXZhY3lfaWQiOiI0YmM2NzNkOTFlNWI2ODY0ZDJjOThiMjEyYTNhNGQ2YTM4NDYyNmFhNzFmMjVkOGZkZDg2NzIyMzk5YWRmMzgzIiwic3diX3BhcmFtb3VudF9wbHVzX3dlYiI6ImQ4ODY4ZjBmLTQ5NTYtNDZlYy04MTdiLTIwNDJjMTljZjY3YiJ9LCJpbnRlcmFjdGl2ZSI6dHJ1ZSwianVyaXNkaWN0aW9uQ29kZSI6InVzX2dlbmVyYWwiLCJwcm9wZXJ0eUNvZGUiOiJwYXJhbW91bnRfcGx1c193ZWIiLCJwdXJwb3NlcyI6eyJhbmFseXRpY3MiOnsiYWxsb3dlZCI6InRydWUiLCJsZWdhbEJhc2lzQ29kZSI6ImNvbnNlbnRfb3B0b3V0In0sImVzc2VudGlhbF9zZXJ2aWNlcyI6eyJhbGxvd2VkIjoidHJ1ZSIsImxlZ2FsQmFzaXNDb2RlIjoiZGlzY2xvc3VyZSJ9LCJmdW5jdGlvbmFsIjp7ImFsbG93ZWQiOiJ0cnVlIiwibGVnYWxCYXNpc0NvZGUiOiJjb25zZW50X29wdG91dCJ9LCJzb2NpYWxfbWVkaWEiOnsiYWxsb3dlZCI6InRydWUiLCJsZWdhbEJhc2lzQ29kZSI6ImNvbnNlbnRfb3B0b3V0In0sInRhcmdldGVkX2FkdmVydGlzaW5nIjp7ImFsbG93ZWQiOiJ0cnVlIiwibGVnYWxCYXNpc0NvZGUiOiJjb25zZW50X29wdG91dCJ9fSwic2V0Q29uc2VudFJlcXVpcmVkIjpmYWxzZSwiY2FjaGVkQXQiOjE3OTUwNDE2Njd9; pin_switch=0; app_launch_count=2; app_launch_date=2026-11-18T22%3A41%3A07Z; app_last_launch_date=2026-11-16T12%3A33%3A40Z; app_launch_session=1; cbsiaa=67147462; CBS_COM=NTNEQ0M1RjkzQjY2RDc3QTNENjdGODJGNUYwODNCNjVDREE1M0UyQ0ZBQTREOTI5QkYyNTJCQ0U4MkU4MjFFQjoxODI2NTc3NjY4MDkxOmVmZWFmYTczMTk5MzViYmE1YzEyZmMzYmVmOWE3NTgxOjMuMDo0NDczMzIwMw; AMCV_10D31225525FF5790A490D4D%40AdobeOrg=1585540135%7CMCMID%7C86614611099537839397762151366571500187%7CMCAAMLH-1795646468%7C6%7CMCAAMB-1795646468%7CRKhpRz8krg2tLO6pguXWp5olkAcUniQYPHaMWWgdJ3xzPWQmdj0y%7CMCOPTOUT-1795048868s%7CNONE%7CvVersion%7C4.4.0%7CMCCIDH%7C1984481108; CBS_DEVICEID=86614611099537839397762151366571500187; s_sq=%5B%5BB%5D%5D; prevPageType=live-tv; utag_main=v_id:01a083adbe57001c0b28d9a5e3ae0506f00350670086e$_sn:41$_se:22$_ss:0$_st:1795043475260$vapi_domain:paramountplus.com$ses_id:1795041574588%3Bexp-session$_pn:5%3Bexp-session$_prevpage:%2Flive-tv%2F%3Bexp-1795045275300; IR_PI=ab569018-22b8-43d5-b571-a55e50c662fb%7C1795128075554; IR_3065=1795041675557%7C0%7C1795041675557%7C%7C; _rdt_uuid=1793662358478.1c121d41-0060-4567-bf0d-f07cb09de5d2; _uetsid=e6fa3110e2da11f18ad90759deba98f7; _uetvid=6277d940d5f211f18169815a2d7273ef; CBS_CP=0; ab.storage.deviceId.8cb8412e-2475-416f-b1df-c03199764b1f=%7B%22g%22%3A%22e844dd22-c6f1-7a3f-6fa3-12a1c921628a%22%2C%22c%22%3A1795041688061%2C%22l%22%3A1795041688061%7D; ab.storage.sessionId.8cb8412e-2475-416f-b1df-c03199764b1f=%7B%22g%22%3A%22e3d784f4-a58a-4866-3a7f-64fbe8bcee47%22%2C%22e%22%3A1795043537355%2C%22c%22%3A1795041737356%2C%22l%22%3A1795041737356%7D; _twsid=1795041574854-43185230.8.1795041762289; graph=%7B%22sv_campaign%22%3A%7B%22ftag%22%3Anull%2C%22siteID%22%3Anull%2C%22clickID%22%3Anull%2C%22subID1%22%3Anull%2C%22subID2%22%3Anull%2C%22subID3%22%3Anull%2C%22cbsClick%22%3Anull%2C%22sharedID%22%3Anull%2C%22promo%22%3Anull%2C%22cbscidmt%22%3Anull%2C%22contentID%22%3A%22860b3c5a-f275-4caf-9f44-a6cff600ff75%22%7D%2C%22cookiePath%22%3A%22%5C%2F%22%7D; CBS_ATTB=sl:g|ts:2026-11-18T22:43:45.271Z',
}

def get_cbs_events():
    try:
        # 1. Get Token
        response = requests.get(
            'https://www.paramountplus.com/live-tv/channels/uefa-champions-league-channel/metadata.json',
            cookies=cookies,
            headers=headers,
            timeout=15
        )
        if response.status_code != 200:
            print(f"Error: Metadata request failed with status {response.status_code}")
            return []
            
        metadata = response.json()
        if not metadata or "CONTENT" not in metadata:
            print("Error: Invalid metadata structure")
            return []
            
        try:
            token = metadata["CONTENT"]["drm"]["aes"]["header"]["Authorization"]
        except (KeyError, TypeError):
            print("Error: Could not find Authorization token in metadata")
            return []

        # 2. Get Events
        carousel_url = 'https://www.paramountplus.com/carousels/collections/configItems/rg/VoQUVc0J62d%2BioDjqMDYM8Vzayms9JPg%2B%2FXQSFBmOUWLbaxWazbn6rluIYutH2IxseozC9PXeRm8qD6NhrcVy%2B7BaCtt%2F8VrlucLBigEb2135P67vlgjtxGds4rMwADky1k1VOaKamVGHUFUrVRtDsmKskTtZZ9KBWNepo6JU5zjlQwYGSghZrIgr6dYu1tSsSHICrug2ca5tPbUCqc0l4OVMTaXNVYZSnT7z2OzKHBDl%2B5T2DIelHWxVEabMBp6ahOSBRtZmTb2bPQvCoQ0QRiedOqi%2BOp1Pg1iQ%2Bc87gC4thkH6Gtt5HZvDaIlCand5Zx2vhE3GtbokZ4FI8NpsZpqlasCMy2Oy8Kv%2FfZ4WuK%2BjSOd1sC7leU6qO3JQU6PGSyTMDTBpA9mCMzQpAN8%2BbEbhn7lYCo6scmCoCiTZ0%2FvE8C3e9JfQXrVOVCMGLtzdx1or4b993APdXSYibvEf8MpPleSmGHIMdtOR%2Fyy0vi4KfmbXNvATqxCGIQBocG4LrjFfvRm0pmc8qw5MrbyOY%2FV74U%2BkVpieGNGDlvZZtCqjGpCN11tYb4q8YWk4tLZRVF5YjXT%2BVTCiU4%2B1JNZlg%3D%3D/offset/0/limit/0/'
        response_events = requests.get(carousel_url, cookies=cookies, headers=headers, timeout=15)
        
        if response_events.status_code != 200:
            print(f"Error: Events request failed with status {response_events.status_code}")
            return []
            
        events_data = response_events.json()
        if not events_data or "result" not in events_data:
            print("Error: Invalid events data structure")
            return []

        results = []
        result_obj = events_data.get("result")
        if not isinstance(result_obj, dict):
            return []
            
        data_list = result_obj.get("data", [])
        if not data_list:
            return []

        for item in data_list:
            if not item or not isinstance(item, dict):
                continue
            
            content_video = item.get("contentCANVideo")
            streaming_url = content_video.get("streamingUrl") if isinstance(content_video, dict) else None
            
            title = item.get("title")
            content_id = item.get("contentId")
            
            thumbnail_data = item.get("thumbnail")
            thumbnail = thumbnail_data.get("url") if isinstance(thumbnail_data, dict) else None
            
            if streaming_url and title:
                results.append({
                    "id": content_id or title,
                    "title": title,
                    "url": streaming_url,
                    "token": token,
                    "image": thumbnail
                })
        
        return results
    except Exception as e:
        print(f"Error: {str(e)}")
        return []

if __name__ == "__main__":
    events = get_cbs_events()
    print(json.dumps(events, indent=2))
