---
title: talon — i wanted to know what homework to do first
date: 2026-12-23
description: from a slow jinja frontend that survived school outages to a homework planner with a protocol, a deterministic scheduler, and a frankly unreasonable number of birds.
tags: python,rust,lms,infra,writeup
---

# talon — i wanted to know what homework to do first

there were a few assignments that, as far as i knew, only my friends and i finished. hunterschools, our blackbaud LMS, was down. we could still open the assignments through an extremely slow python app running on free azure student resources.

it was called aluminum. i wrote it myself, by hand, with jinja templates long enough to make scrolling feel like a form of navigation. the frontend was basic. the architecture was also basic. somehow the thing was surprisingly feature-complete.

- [aluminum and the school outages](#aluminum)
- [bromine and the trouble with cached data](#bromine)
- [forgehacks and the app we built](#talon)
- [weaver, myna, and planning an evening](#planner)
- [lmspec and the meaning of an assignment](#lmspec)
- [osprey and rook](#providers)
- [alula, the mockups, and calamus](#design)

<span id="aluminum"></span>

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

<span id="bromine"></span>

## the screen i could leave open

aluminum got me to the assignment. [bromine](rust-lms-tui.html) was the first time i could leave the assignment list next to my work without feeling like i had devoted half my screen to a school portal. i split it into four views. assignments grouped the work by deadline. classes let me look up the material, announcement, or grade that belonged to a particular class. the feed gave me a view across classes. files got their own view because finding the pdf and doing the reading are already two separate tasks.

the application worked with the mouse as well as the keyboard, which mattered when i was switching between it and whatever i happened to be writing. you could open a file in the system viewer, save it to downloads, or print a pdf after a confirmation. you could also make a personal task and link it to an assignment. that last feature was closer to talon than i realized. the school can tell me that a paper is due. “find the book i cited in the second paragraph” is my task, even if i want to see it beside the paper. i don't want to have to pretend my teacher assigned it.

i used rust for the client as well as the terminal interface, but the two pieces lived in separate crates. the interface could ask for data and receive an event when it was ready. it didn't have to wait for an internet request to finish before it could take another keypress. i used threads and channels because i only needed a few requests in flight. the interface was still responsible for deciding whether the result was relevant to the pane i was looking at.

one bug was that switching between views caused bromine to ask for information for a screen that wasn't open. the test failure had an empty list on one side and a pair of requests for class data on the other. the important thing about going from a web frontend to a terminal was that i could make the interaction cheaper to repeat. eagerly fetching every adjacent screen took some of that advantage away. it also made the program harder to reason about because a request could arrive on behalf of a view the user hadn't asked to see.

## fresh enough to show

bromine recorded when it fetched different kinds of data. class information and rosters could sit for an hour. the feed got a much shorter freshness window. there was no reason to make the entire app wait just because one pane had something more recent to ask for. a failed refresh left the previous information on screen and showed a message. it could be out of date, but i could still see the assignment i'd opened. losing the page in the middle of reading it would have been an even less accurate representation of what the application knew.

i have one pair of first-screen measurements from the old writeup. on my machine, with my account, i saw content after 0.41 seconds in one run with the cache cleared and 0.07 seconds in a second run. that measured when the first content appeared, with one sample in each condition. it gives me a useful example of what a warm cache can do for startup. whether every grade in that first screen reflected the latest change is a different measurement. i like the distinction because it's easy to take a screenshot of a fast-looking list and forget to ask when the list last heard from the school.

the implementation was modest. it wrote a json cache in the background, checked the owner and version on load, and capped how much history it retained. if the on-disk format changed, older data could be discarded. that was an acceptable trade in an app where most of the cache could be fetched again. i would have a different conversation about a student's handwritten estimate, pinned study session, or record of work already done. rebuilding a cache should never be the same operation as clearing the student's plan.

writes needed different treatment from reads. bromine could fetch several things at once, but it sent edits in order. if i changed an assignment's status twice, the second change had to be the last one the server received. the interface could respond immediately and undo its local change if the write failed. i think about that now when i look at a planner checkbox. “i finished my thirty-minute study block” and “the school accepted my assignment submission” can both put a check on a screen. each check needs to come with the right meaning.

## the part of the feed i had actually seen

the activity feed only gave me the newest ten posts. bromine retained entries it had already seen and merged in newer ones. it also folded in class announcements and topics from their own sources. on my account that produced a feed with sixty entries. it still couldn't recover posts from before it started watching, and it could only include material that my account could see. a longer feed was handy. it didn't give me an archive that could answer every question about what had happened in a class.

that matters more once i start using the data to plan somebody's evening. if a worksheet is absent from the latest read, it might be older than the returned window or out of view for another reason. if it was explicitly removed, that's different evidence. an adapter can label the kind of observation it is making. the application can keep the worksheet visible until it knows enough to change the student's plan, or flag that the source hasn't refreshed. deciding how long to keep it or how to ask the student is then a decision i can make in the interface.

this is the part of aluminum and bromine that applies most directly to hawk². a student who opens talon wants to know what they can do next. they don't have time to reconstruct the history of every feed the planner read. i want the app to be able to tell them what it knows, which parts the student supplied, and when the school last had a say.

### turning the response into a type

the harder part was figuring out what the data meant. some fields that looked numeric would show up as strings. some values existed mainly to say that a real value didn't. a status label and the fields underneath it could disagree. an operation that worked in one class might give me a permission error in another. i could make strong types for what i wanted my program to use, but i still needed to decide how to translate each of those cases into the types.

consider a paper due friday. the paper has an assignment record. i might have an extension to monday, somebody else might already have turned it in, and a third person might be excused. if the client flattens all of that into one object named `Assignment`, a perfectly reasonable-looking field called `due` can mean two different things depending on who fetched it. that's manageable while the only reader is me and the only backend is blackbaud. then somebody wants the planner to show the right deadline and suddenly the definition of `due` is architecture.

the old rust client gave me a working vocabulary for one system. i wanted the next client to keep the useful distinctions without making every screen learn blackbaud's dialect. [bromine source](https://github.com/riverxia/blackbaud-tui)

<span id="talon"></span>

## three people and a rather large hackathon project

hawk² was our three-person team for the AI + Education track at forgehacks. we'd worked together before on a valorant telemetry visualization, which involved interpolating movements and dealing with navigation meshes. we went from trying to work out where somebody was between two samples to trying to work out where the missing forty minutes in somebody's evening went. at least the maps were nicer the first time.

our plan was to get an application into students' hands early, then spend the competition improving it. there's a lot you can fake in a clean demo of a school planner. you can pick a day where the data is complete, all the assignments have attractive little names, and the student follows the plan exactly. none of that answers whether a person will still open the thing on thursday, when the teacher posts a second worksheet halfway through the evening and the first worksheet is already taking twice as long as it should.

i'd already spent years getting the school's data onto a screen i liked. i wanted to find out what the screen could do *after* it had the data. five assignments due tomorrow is an accurate dashboard. it's also a very elaborate way of telling me i have a problem. i still have to read through all five, guess how long they take, work out which ones i can split, and figure out whether any of that fits between dinner and sleep.

that's the problem talon is built around.

## the proposed LMS and the app we actually built

the early mockups had four workspaces. overview was for what mattered today. classroom covered classes, materials, assignments, grades and submissions. planner turned the work into time blocks. intelligence covered estimates, study material and course-grounded assistance. we also wanted native classroom workflows, so an existing LMS could be one source of work alongside classrooms talon managed itself.

## what talon does when you sit down to work

the shortest tour of the [current talon repo](https://github.com/hawk-2/talonLMS-prod) starts with an evening, which is a much smaller unit of ambition than "the future of education." you can open the web app with sample data, add homework by hand, or connect a school account in a supported setup. give it the things you want to get done and the time you have. it makes a plan, lets you change it, and keeps track of what actually happened when you started working. talon calls that work session a *flight*. i promise we are aware of how many birds are in this project.

the app is installable from the browser. on an iphone that means adding it to your home screen from safari, and the installed copy has its own browser storage. it currently needs a connection to open. the early sketches called for a tauri desktop app and a separate expo mobile client. those sketches explain some of the original boundaries, but the production repo is where i'd send somebody who actually wants to use talon today. your plan lives in the browser you made it in. the app's storage wrapper can keep the running session usable in memory if persistence throws, which is a smaller promise than saying that work has been saved.

### a deadline is a terrible estimate

"due tomorrow" is a useful thing to know about an essay and a completely useless answer to "can i finish this before dinner?" the estimate needs to carry information the calendar never had. we rate complexity and volume separately, then take 60 percent of the former and 40 percent of the latter. the starter curve is `5 × difficulty^1.4` minutes. a 5 works out to about 48 minutes and an 8 to about 92. the curve is our starting assumption. neither number came from measuring this particular student writing this particular essay.

when there is usable history, the scoring code can fit a personal curve to finished work and blend it with the starter curve. five observations give the two equal weight. if all the observations are at one difficulty, we can fit the scale but have no evidence for changing the slope. we also cap how far the personalization can move the prediction. otherwise a couple of weird sessions become a surprisingly confident theory about how you study. sometimes the explanation for a datapoint is just that you went downstairs for a snack.

some estimates can use model ratings. the app can still use fixed estimates without a configured model, and it can widen an estimate when the available assignment details are thin. that matters because a one-line posting that says "complete the packet" could correspond to almost any amount of work. the number is a planning input you can correct. the assignment remains twenty pages whether or not the model has seen the packet. [estimate code](https://github.com/hawk-2/talonLMS-prod/tree/main/web/src/core/estimates)

the app also tracks actual effort by kind of work. after i finish work and report how long it took, talon can compare that time with what it had estimated for work of the same kind. the history code takes up to ten recent matches. it filters extreme ratios and limits the effect of sparse evidence. with enough usable reports it uses a bounded median ratio. if i spent a long time on one lab report because i had to redo a diagram, the next lab report does not immediately inherit the diagram incident as its defining characteristic. [talon effort history](https://github.com/hawk-2/talonLMS-prod/blob/main/web/src/core/estimates/history.ts)

### the due date goes in the constraint

there's a fun mistake in our [scoring notes](https://github.com/hawk-2/talonLMS-prod/blob/main/docs/scoring.md). we wanted to favor putting harder work in the hours when a student tended to work well, while also accounting for urgency. so the proposed score added a term for how soon each task was due. in an arrangement containing the same tasks, that adds exactly the same number regardless of where we put any of them. the math had successfully noticed the deadline and then given it zero influence over the choice we were making.

the implemented work-window analysis checks the deadline as a placement constraint and uses urgency to decide which tasks get scarce time. if vocab is due at five, the otherwise excellent nine o'clock slot is unavailable. among feasible placements for a small batch, it can search arrangements. for larger batches it uses a greedy placement. this is separate from weaver's day-planning interface, which takes task lengths and fixed intervals and returns a plan plus work it couldn't place. the tests check deadlines at the exact minute, daylight saving changes, and agreement with a brute-force search on small generated cases. i have apparently written a competitive programming editorial about going to bed on time. [work-window tests](https://github.com/hawk-2/talonLMS-prod/blob/main/web/src/core/schedule/index.test.ts)

### when the evening stops resembling the plan

the value of a plan shows up after the first block slips. if i need longer on the current assignment, i want to say so without dragging every remaining block around a grid. talon has ordinary controls for that. it also has a small natural-language interface that can propose the same kinds of edits. the response can ask for more time, request a break, or move a planned block. the app checks that the move refers to a real eligible block and has a usable time. the planner gets the same kind of action it would get from the buttons. the model gets to interpret a sentence. it has no reason to do interval arithmetic. [plan-edit code](https://github.com/hawk-2/talonLMS-prod/blob/main/web/src/core/ask/index.ts)

there's also a browser extension that can offer to readjust an evening after you've spent at least two minutes on one of the sites you chose to time during a work block. it records time on the active tab in a focused window and sends talon information about the visit's timing, without the page URL or title. it offers a choice and leaves the site available. i wanted the useful part of noticing that a plan had slipped, and i would personally close an app that confiscated the browser because i opened youtube. [extension README](https://github.com/hawk-2/talonLMS-prod/tree/main/extension)

### reviewing the work you actually did

the original smart chat sketches covered quite a lot of territory. one narrower thing in the production code is an optional review quiz after a flight. the quiz builder starts with homework the student explicitly finished, picks available source material, and skips assignments without enough to work from. there is a check against just repeating the homework questions, including questions found in attachments. accepted questions have to pass validation and avoid duplicating questions already accepted for that flight. those checks can filter out obvious bad output. they can't establish that every generated question is pedagogically good.

the quiz can be skipped, and a student can dispute a question. completed review results feed a history grouped by course and topic, which gives the app something specific to work with when it suggests another review. the interesting part to me is that "you might want to go over this topic again" can point to an actual piece of work and a recorded answer. i'd much rather build up from that than ask a model to write an unsolicited personality assessment of someone who missed a factoring question. [learning code](https://github.com/hawk-2/talonLMS-prod/blob/main/web/src/core/learning/index.ts)

<span id="planner"></span>

## weaver gets intervals

an assignment description is often a poor way to tell a computer how much work you have. say the instructions ask you to read a chapter, pick evidence about the author's argument, and write a response. a person can see at least three pieces of work in there. the calendar sees a string and a deadline. in the broader design we wanted to capture estimated duration and uncertainty, parts that have to go in order, whether you can split them up, and what you already did. that's a decent use for semantic analysis because the inputs are words people actually wrote.

once you have task lengths and fixed events, you can give the scheduling part to ordinary code. [weaver](https://github.com/hawk-2/Weaver) takes the current day and time as inputs, plus remaining work, pinned blocks, protected time, calendar events, and preferences like a daily cap and useful block lengths. pass the same inputs and you can reproduce the result. the library doesn't have to guess what day it is or how hard your reading is.

say i have 90 minutes left on a paper, dinner is protected, and i've pinned 30 minutes for the paper earlier in the evening. that pin occupies a slot on the calendar and also counts toward the paper. the planner should look for sixty more minutes in the remaining gaps. if it can fit only forty, the last twenty still exist. weaver gives the caller unplaced work back and can flag due work at risk. i would rather see the twenty minutes i can't fit while there's still time to make a decision about them.

some of the funniest details in planning are just clock representation. midnight ends a display day, but a student's evening can continue past it. weaver can carry the prior evening date when planning after midnight. it splits the displayed fixed intervals at the day boundary, and newly planned work blocks stay within a day. calendar imports also have to distinguish a busy interval from an all-day entry or a cancelled event. unless it really is my birthday for twenty-four consecutive busy hours, i would like my homework back.

the repo has an optional hour preference too. weaver can try a placement weighted by preferred hours, then keep it only if it preserves every task's allocated time and doesn't stretch the original plan. estimates, scoring, and decisions about what counts as an urgent assignment belong to the application. weaver can tell me what fits with the time it was given. i still decide whether the plan makes sense.

### an evening that refuses to fit

here's a small made-up evening. i can start at 6:00. dinner blocks 6:35 to 7:00, and i have a call from 7:35 to 8:00. the worksheet takes 45 minutes and is due at 7:40. the reading takes 20 minutes and is due tomorrow. i have a 50-minute limit for new work, after accounting for what i already did earlier. the first two gaps each have 35 minutes. that gets me the 45 before the deadline if i can split the worksheet across them. it leaves enough time for five minutes of reading under the cap. the remaining fifteen minutes of reading should come back as unfinished even if the calendar has a perfectly good open slot after the call.

the same numbers behave differently if the blocks get less usable. say i'm trying to keep sessions at least 20 minutes long. i have a full half hour free at 6:00 and a total of 30 more minutes after that, chopped into three ten-minute gaps. if i ask for 60 minutes on one assignment, thirty can go into the first slot. i'm still looking for a slot for at least twenty of the remaining thirty. adding up gaps on paper gives sixty either way. i'm pretty sure my attention does not have the additivity properties the paper is relying on.

weaver works by sorting the occupied spans and walking them to build the gaps. when dinner overlaps a calendar event, we move the cursor to the farther end of the overlap. i don't pay for the overlapping ten minutes twice, and an event underneath another event can't conjure up a tiny free gap inside it. the screen can show a clipped version of an overlapping fixed block. its original occupied time still counts when the planner looks for space. that's a slightly annoying distinction between what's convenient to draw and what's safe to schedule.

the first placement pass is greedy. it orders work by deadline, uses slack to break deadline ties, and takes the first usable gap. slack there means time until the deadline minus the work still owed on that assignment. a due-today assignment can't be put into a block that ends after its deadline under that pass. work already overdue from a prior date can still get scheduled, with its risk flag intact. ordered parts of an assignment get a floor on their start time based on when earlier planned parts ended. after fitting work, the engine reserves the break before it gives the next job a shot at that gap. a break only gets drawn as a separate block when another work block follows it immediately. when absolutely nothing follows, the calendar doesn't need to assign me a formal recovery appointment.

this is a rule for building one proposal on a real evening. there are inputs where a different order of blocks would place more work. when a plan says something doesn't fit, i can shorten a session, decide what's actually urgent, move a pin, change the cap, or decide the original estimate was nonsense. the option i want the planner to give me is **seeing that something has to give** before i've spent the first half of the evening pretending every task is equally possible. [weaver placement code](https://github.com/hawk-2/Weaver/blob/main/src/plan-engine.ts)

## myna gets an unreliable sentence

[myna](https://github.com/hawk-2/Myna) is the small library around the model call. it takes messages and a validator supplied by the caller. it can pull a JSON object out of a reply and hand it to the validator, which decides whether it can become an estimate, a quiz, or whatever typed result the application asked for. there's a timeout, per-caller rate limits, optional caching, and a way for identical in-flight requests to share work. the application can handle a timeout or unusable answer as a normal result.

there's a fairly important difference between parsing an answer and knowing it's right. if the model sends back the number forty, validation can establish that forty is a number in the range i asked for. it can't establish that the essay will take forty minutes. the useful thing is being able to revise the estimate or log what actually happened, and keep the planner working with the latest number. changing forty to sixty should cost the time it takes to run the planner again.

we also sketched a broader smart chat that could explain concepts using the student's actual course material, turn readings into practice questions, and show which sources an answer used. course documents are input, including when the document happens to contain text that sounds like instructions. access checks belong before retrieval, and consequential operations need explicit authorization outside the model. these were design constraints on the proposed assistant. work on controlled language and compiler-style representations was an investigation into how to make model inputs less ambiguous. getting valid JSON out of a model doesn't settle any of that.

other ideas went further, like giving teachers an aggregate view of deadline pressure across classes. a teacher can see their own calendar. they generally can't see that four other teachers picked the same friday. school-wide workload views would be interesting if we could establish what could be aggregated without exposing anyone's private calendar. for now the simpler question is whether one person can get a useful plan for tonight.

### where the model call ends

there's a separate engineering problem when somebody requests a rating twice, or half a class asks for one at the same time. myna can join identical calls that are still in flight and use a cache when the caller gives it a cache key. the key has to describe the thing the application meant to reuse. an estimate based on yesterday's instructions is a poor cache hit after the teacher adds a written response. the limiter can apply a budget per caller as well as a shared budget. if the model is unavailable, the caller gets a reason it can turn into a fallback. a cache that fails behaves like a miss, so the cache itself doesn't have to become another service the assignment depends on.

all of that code is surrounding work for one call and one validated result. the planner can work without it. to me the important interaction is that i can correct the estimated duration and see the evening change, with the same due dates and the same fixed events. i don't have to ask the model to reinterpret dinner. [myna implementation](https://github.com/hawk-2/Myna/blob/main/src/index.ts)

<span id="lmspec"></span>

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

### the same ID can belong to two different assignments

here's the example i wish i'd started with when i was writing the spec. imagine i link two schools over the course of a year. each has an assignment with ID `42`. they can even use the same provider. now imagine one deletes its assignment. if my local key is just `42`, the resulting behavior depends on which provider i asked most recently. if i attach a study block to it, the block might survive the deletion and point to something from another school. i could take a perfectly good calendar entry for an english essay and turn it into an appointment to do chemistry without ever changing the title.

the ID has to say where the thing came from. provider identifies the kind of system, instance identifies the particular installation or connection, kind tells me what sort of thing the ID names, and then there's the ID the upstream gave me. keeping those pieces in the reference sounds fussy until i try to make a grade link back to a submission, the submission back to an assignment, and the assignment back to a section. i want the references to keep meaning the same thing after i refresh only one provider.

and identity doesn't handle the time dimension. think about a class list that returns a page of assignments and says there are more. one old record is absent on the first page. that absence is compatible with several realities. it could be on the next page, the teacher could have unpublished it, or the upstream could have changed its filter. a sync checkpoint is supposed to tell the client what position it has actually reached. an explicit removal can tell it what went away. if the scope changes, a position in the old scope can't be reused as though it belonged to the new one.

i also want a retry to be boring. if i fetch a batch and crash after saving its records but before recording where i was, the batch can come back. stable event IDs give the consumer a way to recognize the replay. committing the changes and checkpoint together avoids the worse case where the checkpoint advances and there's a hole in the local copy. those are properties of the sync design. a provider whose upstream can only hand it a current list has a different job from one that can supply a durable change stream. the capability interface has to leave space for that difference.

### the course, the section, the student, and the grade

a course can recur. a section is the particular group actually taking it. the assignment belongs to its classroom context, and progress belongs to a student within that context. those relationships are easy to draw as boxes. they're also the reason an integration can keep classroom content, an extension and a grade in different records without forcing a client to guess which of them a teacher edited.

something like a “missing” badge illustrates the difficulty. an assignment with an optional submission might legitimately have no submission object. a required one might be due later for this student. a past-due assignment can still accept work. then there is the case where the adapter can't read submissions at all. a single Boolean will certainly fit into a small message. by the time i make it carry all four of those situations, the size of the message is the least interesting problem.

grades have a similar trap. zero is a perfectly legitimate grade, whether or not i personally want to acknowledge it. a grade that's awaiting publication is a different state, and a grade the student isn't allowed to see is a different problem again. a client needs to keep the distinction as far as the provider can establish it. if the adapter knows nothing about a field, sending a cheerful default makes it harder for the UI to tell the truth.

the fixture test i want out of this is very small. make a synthetic assignment and give one student an extension. give another a submitted state. page through a list where one course errors. then read through a second provider and give its assignment the same numeric ID as the first. a clean table of ten ordinary assignments can look good while every one of those cases is broken. the small synthetic examples can tell me which assumption i actually made. [LMSpec schemas and conformance files](https://github.com/hawk-2/LMSpec)

<span id="providers"></span>

## osprey reads, rook takes requests

[osprey](https://github.com/hawk-2/Osprey) is the current client package between talon and those records. it can talk directly to an adapter through a supplied transport or load an account snapshot through a gateway. it maps assignments, announcements, materials, grades and progress into a form the application can use. it also keeps track of which source loaded successfully. if one school connection fails, osprey can preserve its cached records while showing that source as stale. the records from a healthy source can still update.

there's a direct line from aluminum to that choice. if a request failed, the fact that i could still see the assignment mattered. now there may be several upstreams, and the failure shouldn't erase the evidence i already have from any of them. i might have yesterday's copy of the instructions and need to check for edits. that's a state the UI can explain. a disappearing assignment gives me an entirely different impression.

[rook](https://github.com/hawk-2/Rook) handles the server side plumbing. it gives a caller pieces for an HTTP gateway, including access checks, rate limits, body limits, a gRPC relay, and per-student JSON persistence backed by postgres. the application supplies the routes and school-specific decisions. the auth plumbing belongs here, while the things a student can read or change still depend on the provider and route. there is a limit to how much classroom policy you want to express in a generic request handler.

the production repository keeps checked-in snapshots of osprey, rook, weaver and myna, with the source revisions recorded beside them. you can build talon from one checkout. the trade is that a fix in a library only reaches the app after its snapshot is refreshed. that makes the exact code in a talon revision fairly easy to inspect, and it gives a three-person team one more piece of housekeeping to remember.

### the gateway is a seam i can test

there are two distinctly different questions hiding in “can you get my homework?” the first is whether i can reach the service that knows about my account. the second is whether that service can give me a useful record when i ask. i want to be able to change how the first part works without teaching the assignment screen a new way to render a worksheet.

osprey's direct adapter reader takes a transport supplied by its caller. give it a unary LMSpec operation, a source identity, and a timezone, and it can do the reading and mapping without specifying who owns the server. its browser reader supplies a gRPC-Web transport. the gateway path has a different interface for loading an account snapshot and requesting assignment details. even a source can differ across those paths, but i still want the model the screen consumes to preserve the same due date and progress. the protobuf descriptor used by the library is generated from LMSpec's protocol files. that gives a schema change a concrete place to land before i find myself with a browser-specific handwritten version of the contract. [Osprey source and package documentation](https://github.com/hawk-2/Osprey)

there's a small example in how osprey labels a course. the client gets the label from the section associated with the assignment. the package doesn't pretend that these labels amount to a separate course directory. if i want a complete view of enrollments, including a class that has never posted an assignment, that's a different operation. it's tempting to let the labels i happened to collect turn into a list called “all your courses.” the name would be doing rather more work than the data.

rook is the matching seam on the server. a caller defines routes, request bounds, and what to do with a valid request. that lets us exercise ordinary HTTP behavior with an uninteresting fake route. i can test what happens when a request exceeds its body limit without standing up an LMS adapter. then i can give the route a stub adapter and test what happens when an operation gets a provider error without re-running every HTTP case. the point is to be able to tell which boundary made a decision. if i use one live homework request to test all of it at once, a failed response can be right for six different reasons. [Rook source and package documentation](https://github.com/hawk-2/Rook)

### a write is allowed to have an awkward ending

reading an assignment and changing the student's progress are separate operations. fetching the instructions successfully is good evidence that the student can see the instructions. it tells me extremely little about which progress controls should work. osprey exposes assignment capabilities alongside its assignment operations, and its direct corvus path supports reads and progress changes. a read-only provider still has something useful to offer my schedule. i want the interface to make that usefulness obvious before asking it to make promises about writes.

time makes this worse. suppose i mark a problem set complete in the app and the reply never arrives. “complete” is a claim about the provider state. “we didn't see a reply” is a claim about one network exchange. the status could have changed before the connection gave out. i want to read the current record back before putting another operation on the wire, especially when the action has consequences beyond a local checkbox. if i can't confirm it yet, the honest result is uncertain. this is the same issue that shows up in the native submission mockups, even though a progress change and turning in the actual file are different features.

with reads, i can usually try again and keep the data i already have. that still leaves decisions about what a retry should do to the rest of the app. imagine opening an assignment, loading the dashboard, and waking the laptop at the same time. all three can notice that the provider's copy is old. osprey has single-flight and retry coordination helpers so callers can share work, and the timing helpers accept the current time from the caller. that means a test can move the clock forward directly. having to wait on the wall clock every time i want to test an old record would get me to stop testing old records very quickly.

### four results worth putting in a fixture

the little experiment i'd keep with this layer starts with yesterday's cached worksheet and two sources. the first source comes back normally with an empty result for that view. the second fails. then i'd flip the failures and give the second a newer copy of the worksheet. the two refreshes make it possible to ask which records are old, which records were superseded, and which provider is responsible for each answer. if everything gets collapsed into one global “synced” flag, the test should make that look as ridiculous as it is.

i'd add two more responses to that fixture. one source can return an assignment but offers no edit operation. another accepts the operation in the stub and drops the reply. the expected screens have different explanations. in the first case the app can know the action is unavailable. in the second case it can know only that confirmation didn't make it back. i'd keep those assertions at the interface the UI uses so there's less opportunity for a perfectly good provider error to become a misleading “saved!” toast later.

a fixture can't tell me what a school has rolled out this week. it can tell me what my program does when the school answers with something awkward. use a live test to learn that a case exists, give it a tiny reproducible input, and then i can change the client without needing to reproduce the entire school day. that's the part of the architecture i care about most. a student should be able to see what we know, how fresh it is, and whether that information is enough to make the next decision.

<span id="design"></span>

## figmer and the storage engine incident

[alula](https://github.com/hawk-2/alula) came out of wanting the application to have one visual language across a cramped laptop, a phone, and the mockups. the project separates tokens and styling from the Lit Web Components, with packages for icons and motion. talon uses a copy of the Alula theme for day and night colors, type, spacing and controls. layouts still live in talon, where a planner has different needs from a page full of announcement text.

my friend pronounced figma “figmer,” so naturally we ended up doing a great deal of figmer. the useful mockups were the ones that made us answer questions normal screenshots avoid. what do you show when an assignment's status is unknown? if a submission may have gone through but you lost the response, can the student check before trying again? what does an empty day look like when google classroom loaded but blackbaud didn't? also, can two blocks that both start at four please line up at four. some days the problem is a distributed system. some days the problem is a ruler.

### drawing all the states i used to forget

the four workspaces in the original design were a way to keep four questions from fighting for the same screen. overview answers what changed and what needs my attention today. classroom gives me the source material and official state. planner shows the work competing for the same hours. intelligence is where i might ask for an explanation or turn a reading into revision material. if every announcement, suggestion, grade and pending task gets the same visual priority, the page has handed the prioritization problem right back to me.

on a wide screen we could keep primary navigation across the top and put context alongside the main workspace. on a phone those side-by-side decisions have to be made in a different order. the original mobile mockups used bottom navigation. we talked about carrying over spacing, color, type and interaction decisions to a native implementation without trying to make the phone render exactly the same Web Components as the browser. shared tokens give me a way to say two controls serve the same role. the UI still needs to work on the screen where the control actually lives.

i found the empty states more interesting than the full dashboards. there's a difference between looking at an unused classroom, a disconnected provider, and a classroom with a failed refresh. each might give me an array of length zero. i might need to add a class in the first case, connect an account in the second, or just leave the cached data visible in the third. putting all three through the same “nothing here” component loses the action that makes the screen useful.

the native submission mockups had a tougher version of that problem. imagine i click submit and the request leaves the browser. then my connection drops before i get the response. i know i haven't seen a receipt. i don't know whether the classroom accepted the submission. the design needs a state for checking what happened before inviting me to do it twice. this was in the mockups because it's much easier to discuss while drawing the workflow than after a student has a real deadline and the button says “try again.”

alula is what makes those decisions reusable at the component level. the early work included semantic color roles, density, responsive motion, form controls and keyboard navigation. storybook let a component show focus, disabled and invalid states without having to recreate an entire page for each one. a target like WCAG 2.2 AA says what we're aiming for. reaching it is a property of the screen and the interactions somebody can actually use. the current repository has previews for day, night and narrow layouts, and the Talon theme lives in the same project as the component system. [Alula previews and source](https://github.com/hawk-2/alula)

### calamus, or the part where i gave the laptop a database problem

the storage question started with a mundane workload. the app reads a lot. i can switch classes, sort assignments by date, reopen a plan, and look at a submission without changing anything. then a sync runs and drops in changes from a provider. the local app wants those updates to appear together, and it wants a query that was already running to have a coherent view while that happens. if i keep reading an entire provider snapshot just to answer what's due this week, i've made the network problem smaller and kept most of the work.

in the calamus design, the index is a page-backed B+ tree. when a write changes a branch, copy-on-write makes a new version of the affected pages and lets existing readers keep following the old ones. publishing a root makes the new tree visible. the hard parts begin immediately after that sentence. you need a publication that survives interruptions, a way to verify recovery, and some rule for when old pages are safe to reclaim. a reader with an older snapshot has a perfectly good reason to be using pages the newest tree has stopped referring to.

the transaction model tried to keep work on multiple writes concurrent. each transaction can accumulate its own logical changes and have them checked before publication. a key that was absent at read time matters as much as a key that was present. a range matters too. if i read “every study block in this evening,” someone inserting a block into the range can invalidate the decision i made from that read. looking only at pairs that write the same key can't capture that. the experimental serialization-graph work was an attempt to track the dependencies explicitly. the difficult part is getting the rules and recovery right at the same time.

reactive queries were interesting for a different reason. when a deadline changes, the due-soon list might need an update. the grade view and the document viewer probably don't. a subscription needs to know when the change affects the result it is observing, including when a record enters or leaves the query. keeping that work proportional to the change is where secondary indexes, change feeds, and incremental aggregates start earning their keep.

we exercised an experimental engine against datasets around a million records. some hosted CI runs showed big gains between early and later versions of repeated indexed reads and recovery tests. those measurements pushed development forward because they showed which changes were worth following. the hardware and workload set limits on what they tell me. a hot indexed query from the same test certainly doesn't establish how fast an arbitrary query will be after a laptop wakes up. the things i'd want answered before making it somebody's only copy of their schoolwork include cross-platform recovery, power-loss behavior, and what we promise about the file format after an upgrade.

i still like the storage problem. i also like being able to ship a web planner before finishing it. keeping calamus separate left room to do both.

## back to the homework

the first time aluminum got me through an outage, the useful part was that i could open the assignment. a lot of this project is still organized around that moment. lmspec has to preserve what the assignment means. osprey has to keep the last copy around when a source has a bad day. rook has to deal with the request coming in. myna can help guess how much work the assignment represents, and weaver can tell me whether the work fits before i want to go to bed. alula makes the result look like it all belongs to the same app.

some of the original ideas are still larger than the thing we can run. i'd like to see the native classroom side become useful in its own right, and to see a student take a plan from one provider to another without bringing half the provider's data model with them. the test i'm more interested in right now is wonderfully small. can i open talon after school, see which assignment is worth starting, and still trust the plan after something takes longer than i thought?

i started this because sometimes hunterschools wouldn't tell me what my homework was. i can now get an answer to that question in several programming languages. unfortunately i still have to do the homework.
