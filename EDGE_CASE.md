# Document your edge case here
- To get marks for this section you will need to explain to your tutor:
1) The edge case you identified
In the GET /stats endpoint, if there are no students then dividing by 0 will cause a crash.

2) How you have accounted for this in your implementation
Return 0 for all stats if there are no students with 200 instead of crashing and throwing 404.