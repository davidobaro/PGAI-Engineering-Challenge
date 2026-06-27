# System Architecture

Utilized Bland.ai's API, which dials the  clinic number at +1-805-439-8008 and has a conversation using custom patient personas in config.py. A central script (run_tests.py) handles triggering the calls sequentially, monitoring their execution through  real-time polling loop, and automatically retrieving speaker-labeled transcripts and audio recordings upon call termination. calls have a 6 second window so as to not to run up the cost.

I chose Bland.ai to achieve significant cost efficiency. It was a flat $0.14/minute rate and the fact it already had it's own voice bots so there was no need to secure API keys for AI models sepaately