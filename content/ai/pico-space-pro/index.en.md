---
title: "China's Answer to the Vision Pro, and Spatial Computing's Second Shot"
date: 2026-12-05
authors: [vonng]
summary: >
  I paid a scalper for ByteDance's new PICO Space Pro, which comes in at half the price and less than half the headset weight of the Apple Vision Pro. Between lighter hardware, vibe coding, and an explosion in AI video, the three bottlenecks that stalled spatial computing are starting to give way.
tags: [AI, Agent, Hardware, Commentary]
---

A couple of days ago I came across a review from MediaStorm, China's top tech and filmmaking channel, covering PICO's new spatial computing headset, the PICO Space Pro. It looked interesting enough that I ordered one to play with. Oh, and I paid for it out of [MediaStorm's annual Pigsty subscription fee](https://mp.weixin.qq.com/s?__biz=MzU5ODAyNTM5Ng==&mid=2247493663&idx=1&sn=514023ae9794ef2a629ed4beb05c246d&scene=21#wechat_redirect), so thank you to my patron.

By coincidence, I [wrote a piece](/en/ai/glasses-exp/) about ten days ago on my real-world experience with smart glasses, and ended it with a section on the Apple Vision Pro.

I owned a Vision Pro myself as part of the first wave of early adopters back in 2023. In fairness, even today that machine feels like science fiction; the visual shock the first time you put it on is still one of a kind—**or is it?**

[I Rented Smart Glasses for Three Talks](/en/ai/glasses-exp/)

![Screenshot of Section 6 from my previous post "I Rented Smart Glasses for Three Talks," discussing the ahead-of-its-time Apple Vision Pro](glasses-vision-pro.webp)

## Enter the PICO Space Pro

Then a new Chinese headset showed up at half the Vision Pro's price, with hardware specs that, judging by early reviews, actually top Apple's in several places. Honestly, I was tempted. Sadly, nobody sent me a review unit. I work on databases, not gadget reviews, so nobody ships me loaners. If I want to try one, I buy it myself.

PICO has been releasing 1,000 units a day at midnight. When last night's batch opened, the whole lot vanished in a second; two nights in a row I came up empty. I couldn't be bothered to write a checkout bot just to race scalpers, so I went on Xianyu (China's secondhand marketplace), paid a 1,000-yuan (~\$140) markup, and locked one in from a reseller. My unit doesn't ship until December 11, so I haven't touched the hardware yet, though that won't stop me from laying out what I expect from it.

![PICO's official JD.com store listing: PICO Space Pro starting at ¥13,499, limited to 1,000 units per day across platforms at midnight](jd-pico-space-pro.webp)

I won't recite the spec sheet here. Per-eye 4K Micro-OLED panels, PPD counts, which chip is inside—all of that is public on the product page, and hands-on video reviews are everywhere if you want to look them up. Today I just want to talk about the few things behind this hardware that I actually care about, and the opportunities they open up.

![The PICO Space Pro headset and its tethered external compute-and-battery unit](pico-space-pro.webp)

<https://www.picoxr.com/cn/products/pico-space-pro>

## Why Did the Vision Pro Fail?

Having used the Vision Pro extensively after launch, I'd boil its fatal flaws down to three things:

First, **it is brutally heavy on your neck**. Even with the top strap attached, extended sessions leave your neck sore and your forehead and eye sockets feeling hot and clamped. Looking back, Apple talked itself into an awkward design compromise. Because the Vision Pro was pitched as a standalone spatial computer, Apple insisted on an all-in-one form factor, stacking the main SoC, cooling fans, and a thick slab of curved front glass right onto your face for a total weight of 600 to 700 grams. Yet in practice, you still had to carry a tethered battery brick in your pocket just to get two or three hours of runtime. Apple didn't save the wireless look, and your neck still took the punishment.

Second, **content was scarce and use cases were narrow**. Riding the initial novelty, two days was enough to go through every native 3D video and tech demo on the App Store, after which the headset sat on the corner of my desk gathering dust. Outside of serving as a wireless virtual display for macOS, it had almost no killer apps, and you couldn't even plug a cable straight into a Windows PC to play games.

Third, **it cost way too much**. Thirty thousand yuan (~\$4,200) is steep. Even when geeks gritted their teeth and bought in, the install base was too small to sustain a content ecosystem. I've thought for years that if Apple had borrowed the console playbook from Sony, Nintendo, and Xbox—selling the hardware at a loss to build volume, then making it back on content and software—its cash pile could have swept the market and locked up spatial computing early on. Instead, Apple stayed on its high horse and dragged its feet until Chinese hardware makers matched or beat its specs at half the price, while Apple's own plans for a cheaper headset stalled out.

## What Changed This Time?

When the industry piled into VR and the metaverse a few years ago, the timing was all wrong: headsets were heavy and blurry, and producing 3D content cost a fortune. Today's setup looks completely different. With **vibe coding flooding software supply** on one side and **AI micro-dramas setting off a content boom** on the other, all three bottlenecks that choked the Vision Pro have a real shot at loosening at once.

First, **hardware makers got pragmatic about weight**. PICO didn't skimp on components this generation, and its smartest cut was getting the visor itself down to just over 200 grams, less than half the 600-plus grams of the Apple Vision Pro. That is the right engineering tradeoff. Whether you are at a desk or on a trip, you are stuck with an external battery and a cable either way. Once you accept that, the sensible move is to push all the heavy parts—compute, cooling, and battery—into the tethered pocket puck, leaving only a light display and optical module on your head. Carrying a puck on a cord isn't elegant, but in ergonomics, respecting physics beats strapping a helmet to your skull. Take the load off your neck, and the main physical barrier to long sessions goes away.

Second, **the content supply side now has real traction**. Backed by ByteDance's ecosystem, PICO is well placed to solve the content cold-start problem. As I argued in "[After the Attention Wall, What Keeps the AI Boom Alive?](/en/ai/attention-bottoleneck/)," micro-drama supply has already outrun viewer demand and is hitting the ceiling of human watch hours, so the next step is **raising token consumption density per unit of time**. Moving from flat phone video to 180-degree immersive productions, and eventually to real-time generated 3D interactive worlds, creates a natural black hole for tokens. Rendering and generation still look expensive today, but with compute and token costs falling exponentially like Moore's law, and with micro-dramas facing a regulatory crackdown, pushing into immersive formats is a logical breakout path.

![PICO promotional demo: typing the prompt "I want a tropical rainforest" to generate an immersive world from a single sentence](immersive-world-gen.webp)

Finally, **pricing has come back down to earth**. Official retail runs 16,000 to 18,000 yuan, with launch discounts bringing it to 13,000 to just over 15,000 yuan. Even after paying a 1,000-yuan scalper markup on the top-spec 512 GB version, my all-in price was 16,000 yuan (~\$2,200); counting the launch accessory bundle, that feels fair. Next to Apple's 30,000-yuan sticker, PICO puts a flagship headset in top-end smartphone territory. An iPhone Duo runs 20,000 yuan these days anyway, and trading phone money for a sci-fi headset is math I can get behind.

## A Literal Cockpit

What interests me more than gaming, though, is building a real **agent-fleet cockpit**.

My day-to-day coding and project maintenance already comes down to directing a fleet of coding agents in parallel. On the input side, voice-to-text makes dictating instructions effortless. Where things jam up is the output side: to read terminal logs, review code changes, and watch task queues, I still have to sit upright in an office chair staring at physical monitors on a desk.

I've had a simple wish for a while: **can I curl up on the sofa, or lie flat in bed, and vibe code in comfort?** This headset supplies the missing piece. Once that workflow comes together, it feels like genuine science fiction—like Ender in *Ender's Game* orchestrating starfleets in holographic space over the Ansible.

![Lounging on a sofa in an MR headset while orchestrating a fleet of Codex, Claude, and Antigravity agents](sofa-vibe-coding.webp)

Engineering circles talk constantly these days about the coding agent **harness**: the rig and control console you wrap around models. Until now, that harness has just been a handful of terminal panes on a flat monitor. Put on a lightweight dual-4K headset, though, and you get a **literal agent cockpit**:

![A holographic agent-fleet cockpit arrayed in midair, with a Hongguo micro-drama window tucked in the corner](featured.webp)

Lie back on the bed with half a dozen crisp workspaces arrayed in midair, dictate orders out loud, switch and arrange windows with eye tracking and hand gestures, and take in real-time visual and audio feedback from your entire agent fleet. Dispatch a batch of jobs to compile and run tests in the background, flick a hand to pull up two episodes of a micro-drama, and flick back to the cockpit to sign off on the results once the jobs finish.

Ten days ago, when I wrote that smart-glasses post, I seriously considered buying another Vision Pro for this exact job. After all, if a tool doesn't exist yet, you can just make a wish and vibe-code one together. What stopped me was Apple boxing itself in: too heavy, too expensive, and way too closed. If a developer wants to build scrappy, practical tools on visionOS, the signing, certificates, and App Store review red tape alone will drive away more than half of them. An Android base is much more direct: turn on developer mode, hook it up, and get to work. Whatever you need, you vibe-code it yourself, and the rest of the time you can plug straight into a PC GPU's DisplayPort for gaming or an immersive monitor.

## On the Eve of Ready Player One?

As I've argued before, once you squeeze out the capital-market hype, large models have closed a real commercial loop at scale in only two places: **enterprise coding** and **AI micro-drama entertainment**. Zoom out one level, and that is **AI for Work** and **AI for Game**. Notice where this new wave of MR headsets lands: dead center on the **crossover sweet spot between both cash cows**. To the left, it is a multi-screen coding cockpit for geeks and developers; to the right, it is an immersive giant screen for ordinary people killing time on micro-dramas.

Follow that logic one layer deeper, and plenty of ideas once written off as prohibitively expensive can now be built all over again:

- **On-demand scenes and games**: 3D Gaussian Splatting (3DGS) is going mainstream. Once 3D scenes, models, and real-time interaction logic can be generated in bulk for pennies, the design space for games opens wide. True to form for consumer tech, NSFW content will lead the charge—picture a spatial, fully immersive version of *Love Is All Around* (the hit FMV interactive romance game on Steam), and AI roleplay (AIRP) reaches a whole new level.
- **Low-cost digital twins**: Take database cluster monitoring, server topologies, or industrial ops dashboards, and turn them into a walkable 3D space you can step inside and explore. Previously, building that meant keeping a dedicated 3D modeling and rendering team on payroll, and the ROI never penciled out. Now you can tell a coding agent what you want and spin one up in minutes.
- **Spatial data capture for embodied AI**: Right now, the scarcest training data for robots and embodied AI is first-person footage of fine human manipulation with accurate spatial depth: how a surgeon performs an operation, or how a technician assembles a precision instrument. Lightweight headsets with built-in LiDAR and low-latency passthrough are natural capture rigs for high-grade spatial depth video.

Within the next few years, massive multiplayer online worlds (MMORPGs)—something like the OASIS in *Ready Player One*, a fully immersive *Second Life*, or a next-generation spatial *World of Warcraft*—could take shape right out of this moment.

![Poster for the film Ready Player One](ready-player-one.webp)

We are standing at an interesting new starting point, where plenty of ideas that once felt out of reach finally have every piece of the puzzle in place. As for whether lying in bed in this headset to write code actually works in practice, my unit ships on the 11th. Once I've put real hours on it, I'll report back with a hands-on verdict.
