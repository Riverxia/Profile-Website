---
title: talon — i wanted to know what homework to do first
date: 2026-12-23
description: from a slow jinja frontend that survived school outages to a homework planner with a protocol, a deterministic scheduler, and a frankly unreasonable number of birds.
tags: python,rust,lms,infra,writeup
---

# talon — i wanted to know what homework to do first

there were a few assignments that, as far as i knew, only my friends and i finished. hunterschools, our blackbaud LMS, was down. we could still open the assignments through an extremely slow python app running on free azure student resources.

it was called aluminum. i wrote it myself, by hand, with jinja templates long enough to make scrolling feel like a form of navigation. the frontend was basic. the architecture was also basic. somehow the thing was surprisingly feature-complete.

## the computer lab

before i used mitmproxy or had AI help me sort through traffic, i sat in the school computer lab with chrome devtools open to the network tab. i'd do something in hunterschools and try to figure out which request corresponded to the thing i just did. then i'd look at the response and try to understand what the returned objects had to do with each other. opening a page was easy. figuring out which bits of data belonged to the assignment, the class, or just my view of either took longer.

at one point i knew the sign-in flow well enough that i could have drawn it from memory on a chalkboard. i also remember finding a JSON property with an accidentally inappropriate name and absolutely losing it in the computer lab. i've forgotten the property name. apparently my brain kept the entire diagram and threw out the one piece of information i would actually like back.

## disaster recovery, apparently

i remember hunterschools going down roughly six to ten times a year. that's my recollection from trying to open it, so count it as one student's estimate.

during some of those outages, the official frontend was unavailable while the underlying azure services aluminum talked to were still responding. aluminum still depended on blackbaud for the actual data. it just depended on a different set of components to get that data in front of me. the distinction between those two paths mattered a lot more to me when i had homework due.

aluminum was slow on a good day. during an outage i could wait for a page to render and eventually read the assignment. i would take that trade every time.

then there was the question of who could use it. the free azure resources were already slow under the load i had. inviting the whole school during an outage would have been a fairly efficient way of giving everyone two unavailable websites.

so i integrated cryptolens and issued license keys to my friends when the LMS went down. the keys were free. i needed a way to cap access at what my student infrastructure could handle, and somehow i had ended up running a software licensing system for the privilege of doing homework.

looking back, i had users who needed the thing at specific times, an upstream whose failures i couldn't control, and a hosting budget that constrained who i could let in. at the time i was mostly hoping we'd all get the assignment done.

## the API depends on what your teachers do

i still have the original source. a lot of the research it encodes describes an older blackbaud backend, and migrations have made parts of it unusable. the code is good evidence of what aluminum expected to see. figuring out what the platform does today takes new observations.

discussion boards are the example that keeps coming up. aluminum once supported them, but the old implementation is no longer readily usable and teachers at hunter rarely use them. that leaves me with few opportunities to see how discussions work today. this is still a problem for corvus. an empty class feed tells me what i can see in that class with my account. there's a whole platform behind that one observation, with different school settings, permissions, and teachers doing different things.

authentication has the same problem in a less convenient form. i've seen behavior vary across sessions, and i haven't run enough controlled tests to say which variables explain it. a session ending tells me when i observed it end. a credential lifetime would be a much stronger claim.

## bromine, or how many ways can an assignment be missing

[bromine](rust-lms-tui.html) was my second serious go at the same problem. this time the blackbaud client was typed rust and the interface ran in my terminal. you could read assignments, classes, announcements, topics, materials and grades, browse rosters, download files, and keep track of personal tasks. the cache could put useful information on the screen while the network caught up. a terminal takes up less space than a dashboard, which is handy when the dashboard is supposed to tell you what to do in the other half of the screen.

the harder part was figuring out what the data meant. some fields that looked numeric would show up as strings. some values existed mainly to say that a real value didn't. a status label and the fields underneath it could disagree. an operation that worked in one class might give me a permission error in another. i could make strong types for what i wanted my program to use, but i still needed to decide how to translate each of those cases into the types.

consider a paper due friday. the paper has an assignment record. i might have an extension to monday, somebody else might already have turned it in, and a third person might be excused. if the client flattens all of that into one object named `Assignment`, a perfectly reasonable-looking field called `due` can mean two different things depending on who fetched it. that's manageable while the only reader is me and the only backend is blackbaud. then somebody wants the planner to show the right deadline and suddenly the definition of `due` is architecture.

the old rust client gave me a working vocabulary for one system. i wanted the next client to keep the useful distinctions without making every screen learn blackbaud's dialect. [bromine source](https://github.com/riverxia/blackbaud-tui)

## three people and a rather large hackathon project

hawk² was our three-person team for the AI + Education track at forgehacks. we'd worked together before on a valorant telemetry visualization, which involved interpolating movements and dealing with navigation meshes. we went from trying to work out where somebody was between two samples to trying to work out where the missing forty minutes in somebody's evening went. at least the maps were nicer the first time.

our plan was to get an application into students' hands early, then spend the competition improving it. there's a lot you can fake in a clean demo of a school planner. you can pick a day where the data is complete, all the assignments have attractive little names, and the student follows the plan exactly. none of that answers whether a person will still open the thing on thursday, when the teacher posts a second worksheet halfway through the evening and the first worksheet is already taking twice as long as it should.

i'd already spent years getting the school's data onto a screen i liked. i wanted to find out what the screen could do *after* it had the data. five assignments due tomorrow is an accurate dashboard. it's also a very elaborate way of telling me i have a problem. i still have to read through all five, guess how long they take, work out which ones i can split, and figure out whether any of that fits between dinner and sleep.

that's the problem talon is built around.

## the proposed LMS and the app we actually built

the early mockups had four workspaces. overview was for what mattered today. classroom covered classes, materials, assignments, grades and submissions. planner turned the work into time blocks. intelligence covered estimates, study material and course-grounded assistance. we also wanted native classroom workflows, so an existing LMS could be one source of work alongside classrooms talon managed itself.

the [current Talon repository](https://github.com/hawk-2/talonLMS-prod) is easier to explain by walking through it. you can open the web app, add homework yourself, or use mock data to see what a student's day looks like. the local service can load schoolwork from blackbaud and, with merlin configured, google classroom. the app has an installable web version. the original architecture sketches also had a tauri desktop shell and a react native / expo mobile app. those were different delivery plans from the browser app in this repo.

that smaller loop is worth spelling out. get the assignment onto the screen. estimate the effort. find space for it around things that are already happening. when the evening changes, move the remaining work. when you want to review what you've learned, a configured model can help make a quiz. the app can still make a schedule using fixed estimates when there's no model configured. the calendar should remain usable when the thing that guesses how long a worksheet takes is having a bad day.

## weaver gets intervals

an assignment description is often a poor way to tell a computer how much work you have. say the instructions ask you to read a chapter, pick evidence about the author's argument, and write a response. a person can see at least three pieces of work in there. the calendar sees a string and a deadline. in the broader design we wanted to capture estimated duration and uncertainty, parts that have to go in order, whether you can split them up, and what you already did. that's a decent use for semantic analysis because the inputs are words people actually wrote.

once you have task lengths and fixed events, you can give the scheduling part to ordinary code. [weaver](https://github.com/hawk-2/Weaver) takes the current day and time as inputs, plus remaining work, pinned blocks, protected time, calendar events, and preferences like a daily cap and useful block lengths. pass the same inputs and you can reproduce the result. the library doesn't have to guess what day it is or how hard your reading is.

say i have 90 minutes left on a paper, dinner is protected, and i've pinned 30 minutes for the paper earlier in the evening. that pin occupies a slot on the calendar and also counts toward the paper. the planner should look for sixty more minutes in the remaining gaps. if it can fit only forty, the last twenty still exist. weaver gives the caller unplaced work back and can flag due work at risk. i would rather see the twenty minutes i can't fit while there's still time to make a decision about them.

some of the funniest details in planning are just clock representation. midnight ends a display day, but a student's evening can continue past it. weaver can carry the prior evening date when planning after midnight. it splits the displayed fixed intervals at the day boundary, and newly planned work blocks stay within a day. calendar imports also have to distinguish a busy interval from an all-day entry or a cancelled event. unless it really is my birthday for twenty-four consecutive busy hours, i would like my homework back.

there's also a browser extension that can offer to replan if i spend part of a homework block on a site i've put on my distraction list. it leaves the site open. the interesting response to losing time is to recalculate what still fits, because the old plan quietly assumed i had already done work that i plainly hadn't. the suggestion still needs me to decide whether to take it. [extension source](https://github.com/hawk-2/talonLMS-prod/tree/main/extension)

the repo has an optional hour preference too. weaver can try a placement weighted by preferred hours, then keep it only if it preserves every task's allocated time and doesn't stretch the original plan. estimates, scoring, and decisions about what counts as an urgent assignment belong to the application. weaver can tell me what fits with the time it was given. i still decide whether the plan makes sense.

## myna gets an unreliable sentence

[myna](https://github.com/hawk-2/Myna) is the small library around the model call. it takes messages and a validator supplied by the caller. it can pull a JSON object out of a reply and hand it to the validator, which decides whether it can become an estimate, a quiz, or whatever typed result the application asked for. there's a timeout, per-caller rate limits, optional caching, and a way for identical in-flight requests to share work. the application can handle a timeout or unusable answer as a normal result.

there's a fairly important difference between parsing an answer and knowing it's right. if the model sends back the number forty, validation can establish that forty is a number in the range i asked for. it can't establish that the essay will take forty minutes. the useful thing is being able to revise the estimate or log what actually happened, and keep the planner working with the latest number. changing forty to sixty should cost the time it takes to run the planner again.

we also sketched a broader smart chat that could explain concepts using the student's actual course material, turn readings into practice questions, and show which sources an answer used. course documents are input, including when the document happens to contain text that sounds like instructions. access checks belong before retrieval, and consequential operations need explicit authorization outside the model. these were design constraints on the proposed assistant. work on controlled language and compiler-style representations was an investigation into how to make model inputs less ambiguous. getting valid JSON out of a model doesn't settle any of that.

other ideas went further, like giving teachers an aggregate view of deadline pressure across classes. a teacher can see their own calendar. they generally can't see that four other teachers picked the same friday. school-wide workload views would be interesting if we could establish what could be aggregated without exposing anyone's private calendar. for now the simpler question is whether one person can get a useful plan for tonight.

## lmspec is where i had to define the word assignment

[lmspec](https://github.com/hawk-2/LMSpec) is the provider contract. the older layout had corvus translating blackbaud and merlin translating google classroom. kestrel was a small terminal client meant to prove you could read assignments and progress through that contract without pulling in talon's UI. i borrowed part of the idea from the language server protocol. teach each provider to speak a shared language and the application can work with more than one provider without keeping a separate interpretation of every resource in every screen.

we chose protobuf and gRPC for generated bindings, streaming, and a wire format with rules for what can change without breaking old readers. buf checks schema compatibility. those tools can catch a field number change. they can't tell me whether blackbaud and classroom mean the same thing when they say a piece of work is missing. the decisions that actually kept coming back were about meaning:

| question | what the contract has to preserve |
|---|---|
| both providers returned assignment 42. is that the same assignment? | identity includes the provider, instance, resource kind and upstream ID. |
| which deadline should i put on the calendar? | the assignment can have a normal deadline and the student can have an override. |
| can this student submit here? | the adapter can advertise supported operations and limitations. a client can hide an action the provider can't perform. |
| this record didn't come back. can i delete my local copy? | a sync removal is an event. an incomplete read is evidence that a read was incomplete. |
| do we have a grade? | an absent value, a published zero, and a draft assessment need distinct representations. |

the wire packages also cover the boring parts that are only boring after they work. pagination, file metadata, transfer, enrollments, grading, checkpoints, and enough workload vocabulary for a client to talk about work separately from the original assignment. on the sync side, the plan is to apply a batch and its checkpoint together so a crash doesn't leave the cursor ahead of the local data. if a change can arrive again, replay has to be safe. if a provider can fetch four classes and fails on the fifth, a partial-result design needs a way to say *which* part is incomplete.

corvus made that last distinction painfully concrete. fixtures let us develop against stable examples while live school data was changing. merlin exercised a different set of problems, like how classroom represents a submission that was handed back or reclaimed. the early google adapter was read-only. that was a straightforward test of whether our shared model could admit that a provider supported less than the interface described. i can joke about competing with 1edtech. successfully explaining what an empty response means is a more immediate milestone.

## osprey reads, rook takes requests

[osprey](https://github.com/hawk-2/Osprey) is the current client package between talon and those records. it can talk directly to an adapter through a supplied transport or load an account snapshot through a gateway. it maps assignments, announcements, materials, grades and progress into a form the application can use. it also keeps track of which source loaded successfully. if one school connection fails, osprey can preserve its cached records while showing that source as stale. the records from a healthy source can still update.

there's a direct line from aluminum to that choice. if a request failed, the fact that i could still see the assignment mattered. now there may be several upstreams, and the failure shouldn't erase the evidence i already have from any of them. i might have yesterday's copy of the instructions and need to check for edits. that's a state the UI can explain. a disappearing assignment gives me an entirely different impression.

[rook](https://github.com/hawk-2/Rook) handles the server side plumbing. it gives a caller pieces for an HTTP gateway, including access checks, rate limits, body limits, a gRPC relay, and per-student JSON persistence backed by postgres. the application supplies the routes and school-specific decisions. the auth plumbing belongs here, while the things a student can read or change still depend on the provider and route. there is a limit to how much classroom policy you want to express in a generic request handler.

the production repository keeps checked-in snapshots of osprey, rook, weaver and myna, with the source revisions recorded beside them. you can build talon from one checkout. the trade is that a fix in a library only reaches the app after its snapshot is refreshed. that makes the exact code in a talon revision fairly easy to inspect, and it gives a three-person team one more piece of housekeeping to remember.

## figmer and the storage engine incident

[alula](https://github.com/hawk-2/alula) came out of wanting the application to have one visual language across a cramped laptop, a phone, and the mockups. the project separates tokens and styling from the Lit Web Components, with packages for icons and motion. talon uses a copy of the Alula theme for day and night colors, type, spacing and controls. layouts still live in talon, where a planner has different needs from a page full of announcement text.

my friend pronounced figma “figmer,” so naturally we ended up doing a great deal of figmer. the useful mockups were the ones that made us answer questions normal screenshots avoid. what do you show when an assignment's status is unknown? if a submission may have gone through but you lost the response, can the student check before trying again? what does an empty day look like when google classroom loaded but blackbaud didn't? also, can two blocks that both start at four please line up at four. some days the problem is a distributed system. some days the problem is a ruler.

the early desktop plan had another side project called calamus, a pure-rust embedded storage engine. we wanted indexed local reads, snapshots, concurrent transactions and subscriptions that could tell a screen when relevant records changed. the early design used a copy-on-write B+ tree with snapshot readers and optimistic validation for writes. publishing a durable commit still requires coordination, even if several transactions can do their work in parallel. the part that appealed to me was that checking whether two transactions can coexist turns into a problem about points, intervals and dependency graphs. in competitive programming the judge generally doesn't cut the power halfway through your solution.

calamus was experimental. our early timing runs were on hosted CI and included repeated hot queries, which was helpful for comparing changes within those runs. i wouldn't use them as an estimate of how somebody's laptop will handle every query, and the web app's current storage path should be understood from the production repo. a database engine belongs in the history because it shows how far we followed the local-first idea. it would be a very misleading box to put underneath every request talon serves today.

## back to the homework

the first time aluminum got me through an outage, the useful part was that i could open the assignment. a lot of this project is still organized around that moment. lmspec has to preserve what the assignment means. osprey has to keep the last copy around when a source has a bad day. rook has to deal with the request coming in. myna can help guess how much work the assignment represents, and weaver can tell me whether the work fits before i want to go to bed. alula makes the result look like it all belongs to the same app.

some of the original ideas are still larger than the thing we can run. i'd like to see the native classroom side become useful in its own right, and to see a student take a plan from one provider to another without bringing half the provider's data model with them. the test i'm more interested in right now is wonderfully small. can i open talon after school, see which assignment is worth starting, and still trust the plan after something takes longer than i thought?

i started this because sometimes hunterschools wouldn't tell me what my homework was. i can now get an answer to that question in several programming languages. unfortunately i still have to do the homework.
