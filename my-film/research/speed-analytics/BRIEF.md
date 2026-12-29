# The director's order, 2026-12-24, word for word

STUDIOCRAFT — MAXIMUM PRODUCTION SPEED OPTIMIZATION

My nine-minute Stickman production is taking too long.

Optimize the entire production pipeline permanently while maintaining or improving animation quality.

IMPORTANT: Do not interrupt, restart or lose progress on the current video.

1. INTELLIGENT PARALLEL AGENTS

Investigate the existing four-agent default and six-agent maximum in crew.mjs.

- Benchmark increasing concurrent agents from four to six.
- Investigate safely supporting additional agents when resources and subscription limits permit.
- Dynamically adjust concurrency based on actual performance.
- Allow independent agents to animate different scene batches simultaneously.
- Give each agent separate working files.
- Automatically redistribute unfinished work when agents become available.
- Prevent agents from waiting unnecessarily.
- Preserve existing subscription usage safeguards.

2. PARALLEL PRODUCTION

Where dependencies permit, run these tasks simultaneously:

- Scene animation
- Environment creation
- Character animation
- Lighting preparation
- Sound design
- Caption preparation
- Thumbnail development
- Editing preparation
- Quality control on completed scenes

Do not wait for the entire animation to finish before beginning independent downstream work.

3. BLENDER PERFORMANCE

Investigate and benchmark:

- GPU acceleration.
- Blender initialization overhead.
- Persistent Blender workers.
- Reusable environment and character assets.
- Scene caching.
- Shader compilation caching.
- Geometry instancing.
- Incremental rendering.
- Parallel scene preparation.
- Efficient encoding.
- Duplicate Blender processes.
- Repeated movement and validation checks.

Investigate whether multiple processes are unnecessarily performing identical work.

Optimize CPU and GPU coordination without causing memory exhaustion or resource contention.

4. INTELLIGENT RENDER QUEUE

Introduce a production pipeline where completed and validated scene batches can begin rendering while other agents continue working on later scenes.

Preserve scene continuity and automatically invalidate outdated renders when dependencies change.

Prioritize final production over unnecessary live-preview workloads.

5. ZERO QUALITY REDUCTION

Do not reduce:

- Resolution.
- Genuine 60 FPS.
- Animation complexity.
- Character detail.
- Environment detail.
- Lighting quality.
- Shadows.
- Visual effects.
- Audio quality.
- Editing quality.
- Quality-control requirements.

Optimize how the work is performed.

6. PERFORMANCE MONITORING

Measure:

- Average time per scene.
- Finished scenes per hour.
- Agent utilization.
- Blender startup overhead.
- Rendering throughput.
- Time spent waiting.
- Repeated work.
- Actual production bottlenecks.

Compare performance before and after optimization using equivalent workloads.

Improve remaining-time estimates using real project measurements.

7. QUALITY VERIFICATION

Compare optimized output against existing quality using actual rendered frames, moving previews and audio.

Retain optimizations only when they improve throughput without introducing quality problems.

8. CURRENT PRODUCTION

Apply improvements to the running production only where safe.

Never restart completed scenes unnecessarily.
Never interrupt active workers.
Never destroy cached progress.
Never change subscription or system settings.
Never enable paid API usage.

Implement safe improvements permanently across Normal, Stickman and Roblox production.

My objective is significantly faster production while maintaining premium cinematic quality.

Do not promise a specific speed improvement until you have benchmarked it.ADDITIONAL REQUIREMENT — REAL-TIME YOUTUBE ANALYTICS

Completely overhaul StudioCraft's analytics synchronization system.

Currently, analytics displays historical data ending December 21 even though today is December 24.

I want the freshest accurate information YouTube provides.

1. FIX DATA SYNCHRONIZATION

Inspect sync.mjs and the entire analytics pipeline.

Separate analytics requests where different metrics have different reporting delays.

Independently retrieve:

- Views
- Subscribers
- Watch time
- Average view duration
- Audience retention
- Likes
- Comments
- Shares
- Shorts engagement
- Revenue when eligible
- Individual video performance

Never let a delayed metric unnecessarily hold back fresher metrics.

2. AUTOMATIC REFRESH

- Refresh when opening the dashboard.
- Refresh periodically while viewing analytics.
- Automatically roll dates forward every day.
- Include today's available data.
- Add a manual Refresh Now button.
- Respect YouTube API quotas and rate limits.
- Automatically retry temporary failures.

3. LIVE ANALYTICS DASHBOARD

Add date filters:

- Today
- Yesterday
- Last 60 minutes
- Last 24 hours
- Last 48 hours
- Last 7 days
- Last 28 days
- Last 90 days
- Last 365 days
- Lifetime
- Custom dates

Only offer metrics supported for each timeframe.

Display interactive graphs, growth comparisons and individual video performance.

4. WATCH TIME

Retrieve the latest available watch time independently.

Where authorized and available, check YouTube Studio for fresher information.

Clearly distinguish:

- Confirmed watch time.
- Preliminary data.
- Qualified monetization watch hours.
- Qualified Shorts views.
- Data still processing.

Never fabricate missing data or treat estimated watch time as confirmed.

5. DATA FRESHNESS

Every metric must display its own:

- Last successful refresh.
- Latest reporting date.
- Data source.
- Processing status.

Show clear labels such as Live, Updated, Processing or Delayed.

Never display a successful refresh as proof that the underlying data is current.

6. MONETIZATION TRACKER

Automatically track both monetization paths using verified YouTube Earn data.

Show remaining requirements, progress and historical growth.

7. WEBSITE INTEGRATION

Apply the improved analytics everywhere:

- Home
- Analytics
- My Videos
- Individual video pages
- Daily research
- Idea generation
- Performance reports
- Monetization dashboard

Make everything responsive, smooth and optimized for iPhone.

Implement the actual backend improvements and verify results against YouTube Studio.

Do not interrupt active video production or change account settings.Prioritize exact YouTube Studio dashboard analytics whenever available through authorized read-only access.

The API reports 1,420 subscribers, while Studio confirms 1,422.

Clearly distinguish rounded API values from exact Studio values. Display the freshest verified watch time, views and subscribers, including their source and reporting period.STUDIOCRAFT — COMPLETE YOUTUBE ANALYTICS OVERHAUL

Rebuild StudioCraft Analytics into a comprehensive, automatically updated YouTube analytics dashboard for Brickmind.

I want detailed channel analytics AND individual video analytics directly inside StudioCraft, with a professional, clean interface.

1. OVERVIEW DASHBOARD

Display:

- Exact current subscribers when available
- Subscribers gained today
- Subscribers lost today
- Net subscriber growth
- Total lifetime views
- Today's views
- Yesterday's views
- Last 60 minutes of views
- Last 48 hours of views
- Watch time in hours
- Average view duration
- Engaged views
- Total likes
- Comments
- Shares
- Monthly audience
- Returning viewers
- Estimated revenue when eligible

Include interactive graphs and percentage comparisons against previous equivalent periods.

2. REALTIME ANALYTICS

Create a dedicated realtime dashboard featuring:

- Live subscriber counter
- Hourly views graph
- Last 48 hours performance
- Last 60 minutes performance
- Currently trending videos
- Fastest-growing videos
- Views per hour
- Subscriber changes
- Individual video contributions

Automatically refresh available data without refreshing the entire website.

3. SHORTS ANALYTICS

Create a dedicated Shorts section.

Include:

- Total views
- Engaged views
- Stayed to watch percentage
- Swiped away percentage
- Shown in feed
- Average percentage viewed
- Average view duration
- Watch time
- Likes and dislikes where available
- Subscribers gained
- Shares
- Comments
- Traffic sources

Show a clear green and red horizontal bar comparing stayed-to-watch and swiped-away percentages.

Rank Shorts by retention, viewer engagement, subscriber conversion and performance.

4. VIEWER RETENTION ANALYSIS

I want to understand exactly where viewers are leaving.

For every available video, display:

- Interactive audience retention graph
- Opening retention
- Largest retention drops
- Retention spikes
- Possible rewatch moments
- Strongest and weakest sections
- Average percentage viewed
- Audience remaining at key moments

Synchronize the retention graph with the actual video player.

Clicking a point on the graph should jump to that moment in the video.

Have Claude investigate significant drops by examining the actual footage, narration, captions, animation and editing at those timestamps.

Explain possible causes and suggest specific improvements.

Distinguish observed data from hypotheses.

5. AUDIENCE ANALYTICS

Build a complete audience section.

Include:

- Monthly audience using YouTube's rolling 28-day definition
- Unique viewers
- New viewers
- Returning viewers
- Casual viewers
- Regular viewers
- Subscriber versus non-subscriber watch time
- Audience growth over time
- When viewers are online
- Watch behavior
- Formats the audience watches
- Videos popular with our audience
- Other channels our audience watches
- Other content our audience watches

Display available age and gender demographics using aggregated YouTube reports.

6. DEVICE ANALYTICS

Show which devices viewers use:

- Mobile phones
- Computers
- Tablets
- Televisions
- Game consoles
- Other available categories

Include percentage breakdowns, views and watch time where supported.

Use these findings to improve future caption sizes, composition, pacing and thumbnail readability.

7. TOP GEOGRAPHIES

Add an interactive geographical audience dashboard.

Show:

- Top countries
- Views by country
- Watch time by country
- Average view duration
- Audience percentage
- Subscriber growth where supported
- Geographic trends
- Available subtitle and language data

Include an interactive world map and sortable country table.

Use aggregated audience information to identify potential publishing windows and language opportunities.

8. LONG-FORM ANALYTICS

Include:

- Impressions
- Click-through rate
- Average view duration
- Watch time
- Audience retention
- First 30-second retention
- Suggested video traffic
- Browse features
- YouTube search
- External traffic
- End-screen performance
- Subscribers gained
- Thumbnail performance when available

Keep Shorts and long-form performance separate.

9. INDIVIDUAL VIDEO ANALYTICS

Every published video inside My Videos should have an Analytics button.

Show:

- Thumbnail
- Title
- Publication date
- Time since publication
- Current views
- Views per hour
- Watch time
- Likes
- Comments
- Shares
- Subscribers gained and lost
- Engagement
- Retention
- Audience demographics
- Traffic sources
- Device breakdown
- Geography
- Historical performance

Show performance after:

- First hour
- First 6 hours
- First 24 hours
- First 48 hours
- First 7 days
- First 28 days

Only display historical milestones when actual data exists.

10. RECENT PERFORMANCE

Create a sortable video performance table.

Automatically identify:

- Best-performing recent videos
- Underperforming videos
- Breakout videos
- Highest retention
- Highest subscriber conversion
- Highest watch time
- Most successful hooks
- Best-performing animation style
- Best-performing video duration
- Strongest recurring topics

Allow direct comparisons between videos published for equivalent amounts of time.

11. MONETIZATION TRACKER

Display both YouTube Partner Program qualification paths.

- Qualified public watch hours
- Qualified Shorts views
- Subscriber requirements
- Remaining requirements
- Early-access eligibility
- Full advertising eligibility
- Historical progress

Use verified YouTube Studio Earn figures.

Never confuse general watch time with qualified monetization hours.

12. ACCURATE DATA SYNCHRONIZATION

Use YouTube's authorized APIs and available read-only YouTube Studio access.

IMPORTANT:

YouTube's Data API rounds subscriber counts down.

For example, StudioCraft reported 1,420 while the actual YouTube Studio dashboard showed 1,422.

The same dashboard showed 138.6 watch hours while StudioCraft displayed 84.1 hours for an earlier reporting window.

Prioritize exact verified Studio figures when available.

Separate API queries for metrics with different reporting delays.

Automatically retrieve Studio-only metrics where supported and authorized.

Every metric must include:

- Data source
- Last successful refresh
- Reporting period
- Latest available date
- Exact, rounded, preliminary or delayed status

Never fabricate unavailable information.
Never display missing data as zero.
Never label delayed data as live.
Never calculate swipe-away rates from unrelated metrics.

13. AUTOMATIC ANALYTICS INTELLIGENCE

Integrate analytics into the daily 4 AM research system.

Before creating each day's videos, Claude should analyze:

- Which videos attracted viewers
- Which openings stopped people swiping
- Where viewers abandoned videos
- Which stories retained attention
- Which thumbnails generated clicks
- Which topics gained subscribers
- Which animation styles performed best
- Which countries are watching
- Which devices are most common
- Which publishing times performed well

Apply verified findings to future productions.

Create a daily report titled:

“What we learned from our audience”

Include actionable recommendations for upcoming videos.

14. PROFESSIONAL WEBSITE DESIGN

Organize Analytics into these tabs:

- Overview
- Realtime
- Content
- Shorts
- Long videos
- Engagement
- Audience
- Geography
- Monetization
- AI Insights
- Compare

Include date filters:

Today, Yesterday, 48 hours, 7 days, 28 days,
90 days, 365 days, Lifetime and Custom.

Use:

- Interactive charts
- Smooth animations
- Hover and touch tooltips
- Expandable cards
- Sortable tables
- Video thumbnails
- Fullscreen graphs
- Clear growth indicators
- Professional dark and gold styling
- Excellent iPhone optimization

Keep the default overview simple, with detailed information available when selected.

15. IMPLEMENTATION AND VERIFICATION

Implement the actual backend, synchronization, database storage, historical snapshots and frontend.

Verify the available metrics against YouTube Studio.

Report which metrics are fully automated, which are delayed and which YouTube does not expose.

Respect API quotas and existing permissions.

Do not interrupt my current production.
Do not change YouTube settings.
Do not purchase anything.
Do not upload or publish anything.

Make StudioCraft Analytics the central place where I can understand my entire channel and improve future videos.
