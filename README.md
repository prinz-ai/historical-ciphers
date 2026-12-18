# Historical ciphers

This repository brings together historical letters, telegrams, and radio intercepts deciphered with AI assistance, in whole or in part.

[How to check & cite](#how-to-check-and-cite)

## Browse the collection

| Date | Entry | Reading | Start | Published / announced |
| --- | --- | --- | --- | --- |
| 1890 | Pauncefote to Stanley | Archival match, partial key | [Read →](#pauncefote-to-stanley-1890) | 18 Dec 2026 (UTC) |
| 1710 | Torcy to the plenipotentiaries | With caveats | [Read →](#torcy-to-the-plenipotentiaries-1710) | 18 Dec 2026 (UTC) |
| 1756 | Hellen to Frederick II | Partial | [Read →](#hellen-to-frederick-ii-1756) | 18 Dec 2026 |
| 1522 | The future Clement VII and the Duke of Urbino | Partial | [Read →](#the-future-clement-vii-and-the-duke-of-urbino-1522) | 17 Dec 2026 |
| 1921 | Moscow and Berlin | See notes | [Read →](#moscow-and-berlin-1921) | 16 Dec 2026 |
| 1680 | Leopold I to Charles II | See notes | [Read →](#leopold-i-to-charles-ii-1680) | 16 Dec 2026 |
| 1932 | Hussey to Koo | See notes | [Read →](#hussey-to-koo-1932) | 15 Dec 2026 |
| 1841–43 | Zeschau to Seebach | See notes | [Read →](#zeschau-to-seebach-18411843) | 13 Dec 2026 |
| 1878 | Machain to Godoi | See notes | [Read →](#machain-to-godoi-1878) | 17 Nov 2026 |
| 1593 | The Desportes letters | See notes | [Read →](#the-desportes-letters-1593) | 2 Oct 2026 |
| 1918 | German radio intercepts | See notes | [Read →](#german-radio-intercepts-1918) | 17 & 19 Sep 2026 |

<br>

## Pauncefote to Stanley (1890)

*[Published here 18 December 2026 UTC](https://github.com/prinz-ai/historical-ciphers/commit/1d9c8680d6444affdc4d1792566b4ec7a1ce896d) · prinz and GPT-6.3 Astra*

On 13 April 1890, Sir Julian Pauncefote sent [120 digits](https://heritage.canadiana.ca/view/oocihm.lac_reel_t201/24) from Washington to Lord Stanley of Preston in Ottawa. Four frames earlier on the same reel, a [Canadian office copy](https://heritage.canadiana.ca/view/oocihm.lac_reel_t201/20) explains what happened to a new draft of the Bering Sea convention.

> A letter from me with new draft Convention which I hope will meet with the approval of your Gov’t, was crossed by your telegram of today. I much regret the error in the transmission of the previous telegram.

A small handwritten **24** on the copy led us to a [schedule](https://heritage.canadiana.ca/view/oocihm.lac_reel_t201/1478) that identifies the cipher by sender, recipient and date. The next two entries match too. The [paper trail](pauncefote-1890/README.md#why-this-copy-fits) makes the identification highly likely, though Pauncefote himself could find no record of a telegram dated the 13th when he looked a year later.

The figures suggest the opening was **“Your telegram [of] today.”** The office copy puts that phrase later. Reading the digits in fours gives 30 groups. Four have strong support from other messages and a fifth depends on whether one handwritten digit is a 3 or an 8. The exact wording remains open.

[Interactive reader and evidence](pauncefote-1890/README.md#explore-the-evidence) · [Four lines and partial key](pauncefote-1890/lines.md) · [Study (PDF)](pauncefote-1890/Pauncefote-1890.pdf) · [All 30 groups](pauncefote-1890/april.tsv)

<br>

## Torcy to the plenipotentiaries (1710)

*[Published here 18 December 2026 UTC](https://github.com/prinz-ai/historical-ciphers/commit/f2fefcf263a54742baae4fd3a9457e98652aec73) · prinz and GPT-6.3 Astra*

On 3 April 1710, [the Marquis de Torcy](torcy-1710/README.md) wrote from Versailles to d’Huxelles and Polignac, Louis XIV’s envoys at the peace talks at Geertruidenberg. A reply to a Dutch pamphlet was ready for distribution. Torcy had stopped it.

> “I have held back a reply to one of them, although it has already been printed.”

The [French draft](torcy-1710/NOTES.md#the-two-witnesses) shows what worried him. Someone crossed out *nuire à la négotiation* (“harm the negotiations”) and wrote *vous embarrasser* (“put you in difficulty”). The [British intercept](torcy-1710/lines.md#groups-586-to-594) preserves the revision in six numbers, `77 486 521 705 5 648`. Torcy left the decision to the two men conducting the talks.

The draft lets us read all six passages in cipher. We aligned **all 690 groups** and found support for **273 of the 285 values** in other letters with French written above the numbers. Twelve values still depend on the draft or context, and [ten uses disagree with the proposed key](torcy-1710/NOTES.md#transcription-doubts).

[Interactive reader and scans](torcy-1710/README.md#explore-the-evidence) · [Working key](torcy-1710/evidence/key.tsv) · [Illustrated edition (PDF)](torcy-1710/Torcy-1710.pdf) · [All 76 lines](torcy-1710/lines.md)

<!-- translations:torcy -->
<details>
<summary><strong>English translation</strong> · 3 April 1710 · Versailles</summary>
<p><sub>Plaintext &nbsp;·&nbsp; <a href="torcy-1710/lines.md">In cipher</a></sub></p>
<p>Versailles, 3 April 1710</p>
<p>Gentlemen, since your courier left, I have received the letter you did me the honour of writing on the 27th of last month. The one you sent me for the King on the 29th reached me last night. I read both to His Majesty, together with the copies enclosed in the latter. The long dispatch you will have received by your courier answers the main points of these letters. So by this regular post I shall add little to what you now know of the King’s intentions.</p>
<p>Last year Mr Van der Dussen spoke to me on behalf of the very same Protestant ministers he mentioned to you when he last saw you. I reported the matter to His Majesty. As far as I can remember, it was then found that the ministers were being held in castles, where they had been sent for preaching to the new converts in defiance of the prohibitions. They were not on the galleys. This is plainly a matter solely of enforcing His Majesty’s ordinances. Since foreigners have no interest in it, it will be difficult to give weight to their representations on so delicate a matter. Priests discovered in England are treated far more harshly than the ministers in France about whom you were approached.</p>
<p><a href="torcy-1710/Letter.md#groups-1-to-162" title="In cipher · View the source">Several letters from private individuals speak of peace in the same terms as the letter dated 25 March that you sent. I think those who favour peace will get more of a hearing once it is clear in Holland that preparations for the campaign really are under way here and that the outcome could go either way. There is food for thought when one sees on one side generous offers and certain advantages, and on the other much uncertainty and a complete reversal if the course of the war fails to meet our enemies’ hopes.</a></p>
<p><a href="torcy-1710/Letter.md#groups-163-to-275" title="In cipher · View the source">You point out, gentlemen, and with good reason, how useful it would be to the King’s service to have ministers of sufficient standing in Stockholm and Copenhagen just now to take advantage of circumstances that could certainly be put to good use. I think one of the greater misfortunes of this war is that we are in no position to send those ministers and have them work to good effect.</a></p>
<p><a href="torcy-1710/Letter.md#groups-276-to-435" title="In cipher · View the source">Abensur carries too little weight for you to use him as you had intended. His overtures would have achieved nothing. You will have seen from the letter your courier will by now have delivered that it would have been unwise to give the King of Denmark just cause for complaint. The King therefore very much approved, gentlemen, of your sound reasons for abandoning your first idea. Abensur is full of zeal, but his affairs are in a very bad way, and a man in need who receives no help finds it very hard to supply good intelligence.</a></p>
<p><a href="torcy-1710/Letter.md#groups-436-to-604" title="In cipher · View the source">Writers in Holland turn out a great many bad pieces that circulate under various titles despite the peace negotiations. These writings still make an impression in France, perhaps even more so than abroad. I have held back a reply to one of them, although it has already been printed. I thought that while you were negotiating, nothing should be put before the public that might disrupt your work. I am sending you the reply nevertheless. If you judge, gentlemen, that it contains nothing that might put you in difficulty, we shall let it circulate.</a></p>
<p><a href="torcy-1710/Letter.md#groups-605-to-651" title="In cipher · View the source">I still have another reply in my hands, this one to the letter addressed to ‘Milord’ that you sent me from Valenciennes. I shall send you this reply by the next regular post or by the first courier.</a></p>
<p><a href="torcy-1710/Letter.md#groups-652-to-690" title="In cipher · View the source">Petkum will have told you that the King of Denmark had accepted the neutrality proposed to him by the Dutch for Scania. I still see no confirmation of that report.</a></p>
<p>I remain, etc.</p>
</details>
<!-- /translations -->



## Hellen to Frederick II (1756)

*[Published here 18 December 2026](https://github.com/prinz-ai/historical-ciphers/commit/206e07733d357a73da349f6e0418ca2801ac084b) · prinz and GPT-6.3 Astra*

On 7 September 1756, [Bruno von der Hellen](hellen-1756/README.md) reported from The Hague on his efforts to justify Prussia’s invasion of Saxony. In the middle of a sentence about his visits, the king’s envoy switched to numbers.

Five weeks later, Hellen sent a courier to warn Wesel of a possible attack. He expressly forbade him to alarm the country. Two Dutch registers preserve [that warning in French](hellen-1756/October.md#o215-to-o300). A third gives it in cipher. In *défendant*, `1451` stands for *défen*. In *expressément*, `427` stands for *se*. Put those two numbers together and we can read the last word of [Hellen’s argument in September](hellen-1756/lines.md#s373), *défense*.

> “Your Majesty is in no way the aggressor, but is acting in [legitimate?] self-defence.”

We have working readings for **466 of the 514 September groups**. Of these, 328 draw on October, 137 are further proposals and one is restored from the other copy. Another 31 are tentative and 17 remain open, including [the name of the man Hellen spoke to](hellen-1756/NOTES.md#the-speaker).

<!-- translations:hellen -->
<details>
<summary><strong>English translation</strong> · 7 September 1756 · Dispatch 72</summary>
<p><sub>Plaintext &nbsp;·&nbsp; <a href="hellen-1756/September.md">In cipher</a></sub></p>
<p>I received the dispatches of 26 and 31 August, together with the printed papers enclosed.</p>
<p>I lost no time in having the summary Your Majesty sent me printed in the newspapers here. I venture to assure Your Majesty that it is having a very good effect in this country. The public seems largely to have shaken off the impressions the court of Vienna tried to instil.</p>
<p>Yesterday I also conveyed the contents of Your Majesty’s dispatch to the ministers of the Republic, Prince Louis of Wolfenbüttel [Louis Ernest] and the Spanish ambassador [the Marquis de Grimaldi]. I did all I could to convince them further of Your Majesty’s moderation towards the court of Vienna and of the absolute necessity of taking precautions concerning Saxony. I gave each a copy of the declaration Your Majesty had published.</p>
<p>This morning I will make the same representations to Baron van Wassenaer, who is presiding over the States General this week for the province of Holland. I did not meet him yesterday <a href="hellen-1756/lines.md#s1" title="In cipher · View the source">and tomorrow I intend to visit the [burgomaster?] of [Amsterdam?], who is [a delegate?] at the present assembly [of the States?].</a></p>
<p><a href="hellen-1756/lines.md#s26" title="In cipher · View the source">I can assure Your Majesty that, [in general?], all impartial observers approve of your conduct.</a> <a href="hellen-1756/lines.md#s47" title="In cipher · View the source">Drawing on the example of [1744?] [· ?] and [1745?], I explained in such detail the reasons that [oblige?] Your Majesty to deal with Saxony as you are doing that no one could fault your conduct or [contradict me?].</a></p>
<p><a href="hellen-1756/lines.md#s102" title="In cipher · View the source">It is true that the [news?] [that?] came of it last [Friday or Saturday?] caused [considerable?] [consternation?] on the [Amsterdam?] exchange and among those with an interest in Saxon treasury debt.</a></p>
<p><a href="hellen-1756/lines.md#s147" title="In cipher · View the source">The duke [Louis Ernest of Brunswick-Wolfenbüttel] told me that Your Majesty was acting quite rightly. Since you [see no assurance of safety?], you are taking care to protect your rear, [and?] especially after what happened to you in the last war.</a></p>
<p><a href="hellen-1756/lines.md#s197" title="In cipher · View the source">[The Marquis de Grimaldi or Hendrik Fagel?] told me he wished [the Empress-Queen, Maria Theresa, or her court?] could resolve to give a more satisfactory answer to Your Majesty’s last declaration, and that without it Your Majesty [is in the right?].</a></p>
<p><a href="hellen-1756/lines.md#s238" title="In cipher · View the source">[I reply?] [to him?] that [Baron von Reischach, Austria’s envoy?] himself admitted that his court was not [in?] […]. [From this?] he [must infer?] that [it?] has no intention of attacking Your Majesty.</a></p>
<p><a href="hellen-1756/lines.md#s280" title="In cipher · View the source">[I replied to him?] that this [argument?] proved precisely [the opposite?],</a> <a href="hellen-1756/lines.md#s299" title="In cipher · View the source">that if [he?] admitted [they?] were not [quite?] ready, [he was conceding?] at the same time [that they?] were only waiting to be so,</a> <a href="hellen-1756/lines.md#s328" title="In cipher · View the source">and that Your Majesty was therefore quite right to act before [the court in Vienna?] did,</a> <a href="hellen-1756/lines.md#s342" title="In cipher · View the source">and that when Your Majesty went out to meet an enemy who [was] about to fall [upon?] you as soon as he had all his [forces assembled?],</a> <a href="hellen-1756/lines.md#s373" title="In cipher · View the source">Your Majesty is in no way the aggressor, but is acting in [legitimate?] self-defence.</a></p>
<p><a href="hellen-1756/lines.md#s396" title="In cipher · View the source">He thanked me for explaining the reasons that obliged Your Majesty to enter Saxony. He found [nothing?] to object to in them,</a> <a href="hellen-1756/lines.md#s430" title="In cipher · View the source">[If?] […] [that?] […] [much?], [adding with a laugh?] that he did not want to be an enemy of Your Majesty, who could act at once with [such?] speed and [so much?] vigour.</a></p>
<p><a href="hellen-1756/lines.md#s474" title="In cipher · View the source">This [minister?], I am convinced, secretly hopes that Your Majesty will give the Austrians a good drubbing, for at heart he has little liking for them, and that through a successful war …</a></p>
<p><em>The register breaks off here.</em></p>
</details>

<details>
<summary><strong>English translation</strong> · 12 October 1756 · Postscript to dispatch 82 and enclosure</summary>
<p><sub>Plaintext &nbsp;·&nbsp; <a href="hellen-1756/October.md">In cipher</a></sub></p>
<p>Baron de Grovestins, general of cavalry, governor of Ypres, master of the horse to Her Royal Highness the Princess Governor [Anne of Hanover] and colonel commanding her bodyguard, came to see me a few days ago. He told me how keen he was, should the Austrians or the French actually venture to invade Cleves, for Your Majesty to let his son, already an officer, and Messrs de Saumaise and de Misson, both pages to Her Royal Highness with the rank of lieutenant, make their way into Wesel and serve there if the enemy laid siege to the town.</p>
<p>They were very young men, he admitted, but had been taught engineering and military architecture. They had applied themselves so well that they had made very good progress and hoped they might be of some use as assistant engineers.</p>
<p>His son had already put some of his theory into practice, working with the engineers on repairs to the old fortifications of Namur and on the latest additions.</p>
<p>He would vouch for their conduct. All three were sensible and willing. He earnestly asked me to lay his respects at Your Majesty’s feet and beg permission for these young men, whom he would send with a good, experienced officer, to serve under the glorious colours of so great a prince in the defence of the fortress of Wesel, if the enemy really were to attack it.</p>
<p>I felt bound to pass on General Grovestins’s request and beg Your Majesty to tell me what answer I should give him.</p>
<p><a href="hellen-1756/lines.md#o1" title="In cipher · View the source">I had asked the Duke of Wolfenbüttel [Louis Ernest] to pass on at once any [news of the Austrians or the French, or reports of their movements?] in the direction of Cleves. Yesterday morning he entrusted me with an extract that had just arrived from an officer whom the state keeps at Liège expressly to send reports. The officer states positively that the Austrian troops in the Low Countries, commanded by the Prince of Salm, were to set out the day after tomorrow, cross the Meuse at Roermond and break into Your Majesty’s part of Guelders.</a></p>
<p><a href="hellen-1756/lines.md#o130" title="In cipher · View the source">A substantial body of French troops was to follow them, marching independently of the force going through Alsace into Bohemia.</a></p>
<p><a href="hellen-1756/lines.md#o163" title="In cipher · View the source">I cannot vouch for the truth of this intelligence. Yet it seemed too important to me to delay informing the governor of Wesel. The Duke of Wolfenbüttel, whom I consulted on this point, himself advised me to do so.</a></p>
<p><a href="hellen-1756/lines.md#o215" title="In cipher · View the source">For this purpose I sent off Mr [Olfeçon or Olffen?], comptroller of Your Majesty’s estates. He happened to be here on postal business relating to Wesel. I gave him a letter to deliver personally to the commandant, [Field Marshal Friedrich Wilhelm von Dossow]. I enclosed the original extract in it but expressly forbade the bearer to alarm the country.</a></p>
<p><a href="hellen-1756/lines.md#o301" title="In cipher · View the source">As he is a sensible young man and full of zeal, I trust he will carry out this errand quietly. I hope Your Majesty will approve of my conduct even if the news should prove false or premature. The commandant will be able to check it at once. [· ?]</a></p>
<p><a href="hellen-1756/lines.md#o377" title="In cipher · View the source">I have informed the Marquis d’Angeleli of the contents of Your Majesty’s personal postscript of 21 September. He accepts Your Majesty’s gracious offers with the deepest respect. He takes the liberty of asking Your Majesty’s wishes on the following points.</a></p>
<p><a href="hellen-1756/lines.md#o443" title="In cipher · View the source">First, he assumes that Your Majesty will wish him to choose experienced and deserving officers instead of selling the company commands. He will submit a list of his choices. On that understanding, he expects Your Majesty to bear the cost of raising the troops.</a></p>
<p><a href="hellen-1756/lines.md#o509" title="In cipher · View the source">Second, he does not know whether His Majesty will want a lieutenant-colonel in this corps. A major will be needed in any case. He hopes that both the major’s company and his own will each have one extra officer, a captain-lieutenant.</a></p>
<p><a href="hellen-1756/lines.md#o567" title="In cipher · View the source">Third, as regards the junior regimental staff, he trusts his corps will be treated on the same footing as the others in Your Majesty’s service.</a></p>
<p><a href="hellen-1756/lines.md#o606" title="In cipher · View the source">He is otherwise making arrangements to leave here. If Your Majesty sees fit to send me his commission, I will take care to withhold it until he has shown me his formal discharge.</a></p>
<p>Colonel Lentulus passed through here yesterday. Mr Yorke [Joseph Yorke, the British envoy] immediately gave him an order for a special boat so that he could make the crossing all the sooner. Here is a letter the colonel gave me to send to Your Majesty.</p>
<p><em>Enclosure from Colonel Lentulus · 10 October 1756</em></p>
<p>Sire,
In accordance with Your Majesty’s orders I set out on the fourth of this month and reached The Hague this morning. I leave again immediately.</p>
<p>Prince Louis of Brunswick [Louis Ernest] spoke to me. I could tell how strongly he supports Your Majesty. He even told me that he would do all he could to get the Republic to increase its forces.</p>
<p>We have firm intelligence that on the fourteenth the Austrians will march on Cleves by way of Hanover. I met General [von Stammer?] in the service of the reigning Duke of Brunswick [Charles I]. He tells me the troops were ready. It all depends on the decision of His Britannic Majesty [George II].</p>
<p>As I pass through Holland I find the whole population on Your Majesty’s side. They are holding public festivities to celebrate the glorious victory you have just won [at Lobositz]. I shall hurry as fast as I can, for if you keep winning victories I shall no longer know where to find you.</p>
<p>Lentulus.</p>
</details>
<!-- /translations -->

[7 September in French and English](hellen-1756/September.md) · [12 October and enclosure](hellen-1756/October.md) · [Printable edition (PDF)](hellen-1756/Hellen-1756.pdf) · [All 96 lines](hellen-1756/lines.md) · [Working key](hellen-1756/key.tsv)

## The future Clement VII and the Duke of Urbino (1522)

*[Published here 17 December 2026](https://github.com/prinz-ai/historical-ciphers/commit/fc7b22b3422c77abd3fdf0fb0a09b66606a99fc2) · prinz and GPT-6.3 Astra*

On May 14, 1522, [Cardinal Giulio de’ Medici](clement-1522/README.md) wrote from Florence about an offer from Ascanio Colonna’s envoy. The envoy wanted the answer in writing. Giulio refused. He would get word to Ascanio another way.

Eight signs on [the back of the letter](clement-1522/lines.md#v3) give `I N S C RI P TI S`, *in scriptis*, “in writing.” In cipher, the future Pope Clement VII tells his correspondent why he could not accept the proposal. It would mean betraying the Duke of Urbino.

We have strong or probable readings for **351 of 368 words and fragments in cipher**. Eleven are tentative and [six remain open](clement-1522/README.md#what-remains-open). We still don’t know who received the letter.

<!-- translations:clement -->
<details>
<summary><strong>English translation</strong> · 14 May 1522</summary>
<p><sub>Plaintext &nbsp;·&nbsp; <a href="clement-1522/Reading.md">In cipher</a></sub></p>
<p>Venerable and most dearly beloved to us.</p>
<p><a href="clement-1522/lines.md#r1" title="In cipher · View the source">We spoke with Lord Ascanio’s man. To tell you the truth, we found less substance in the proposal than there had perhaps seemed to be at first.</a></p>
<p><a href="clement-1522/lines.md#r3" title="In cipher · View the source">The best proposal he made was that for the present he was willing to help us against the Orsini,</a> <a href="clement-1522/lines.md#r5" title="In cipher · View the source">and that afterwards, for all the alliance they have with the Duke of Urbino, all their troops and others should be turned against that same man.</a></p>
<p><a href="clement-1522/lines.md#r7" title="In cipher · View the source">Since we never wished to deceive anyone, we did not think we should accept the proposal or betray the duke in such a way.</a></p>
<p><a href="clement-1522/lines.md#r8" title="In cipher · View the source">We tell you this for the information of Messer Augustino and yourself.</a></p>
<p><a href="clement-1522/lines.md#r10" title="In cipher · View the source">Let nothing be said about it, to avoid displeasing Lord Ascanio. His man has been persuaded, and he did not seem displeased at the thought, that his master could prevail without such great expense.</a></p>
<p><a href="clement-1522/lines.md#r13" title="In cipher · View the source">That is, through Don Gio. and [Y] we should try to obtain the state of Urbino from [the pope?], in view of his claims, service and merits, and the offence and rebellion of the other man,</a> <a href="clement-1522/lines.md#r16" title="In cipher · View the source">and that in this way he would get help much more easily from all those who depend on [X …] and on [Y].</a></p>
<p><a href="clement-1522/lines.md#r18" title="In cipher · View the source">And in this way Messer Augustino can [also?] speak to him and show him that we have written to him [what?] is set out above about securing the [consent?] of [the pope?],</a> <a href="clement-1522/lines.md#r21" title="In cipher · View the source">and that, given the pact made with Ur⟨bino⟩ [against hostilities?] […] the military contract, we cannot at present agree to this consistently with our honour and the integrity we have maintained up to now</a> <a href="clement-1522/lines.md#r23" title="In cipher · View the source">[con non …] the duke […] we would have done it […] this republic was free. We offered ourselves for it.</a></p>
<p><a href="clement-1522/lines.md#v2" title="In cipher · View the source">The man in question wanted us to give him the whole thing in writing. We did not think it right to do so.</a> <a href="clement-1522/lines.md#v4" title="In cipher · View the source">But we did tell him that we would make it known to Lord Ascanio by another route.</a></p>
<p><a href="clement-1522/lines.md#v5" title="In cipher · View the source">We would be most grateful if you could leave the said lord as satisfied as possible, adding to the reasons already given all the others that [might occur?] to Messer Augustino and to you.</a></p>
<p><a href="clement-1522/lines.md#v9" title="In cipher · View the source">And Don Gio. may be told that, with his knowledge, we have gone [so?] far with Urbino, [as regards?] the forces of these men, that there is no turning back [v11.22].</a></p>
<p>The Most Reverend Cardinal of Sion would like us to lend [him?] a thousand ducats. Certainly, if this has ever been difficult for us, now it is quite impossible, and … <a href="clement-1522/lines.md#v12" title="In cipher · View the source">especially since we also have to help the undertaking at Genoa, which we regard as more than our own, and [still?]</a> <a href="clement-1522/lines.md#v14" title="In cipher · View the source">we do not know how to provide even this small measure of help.</a></p>
<p>We have thought of a way, if it were possible, for the said cardinal to be helped by Lord Don Gio. with a thousand [ducats out of the nine?] which, as you know, we are to receive. [Messer Augustino?] can speak to His Excellency about it. But without his knowledge and consent we have been unwilling to propose this course or to answer in this way. If he approves, you will work to see it through and make sure the said cardinal is helped. If he does not, you will offer His Most Reverend Lordship all …</p>
<p>… our goods there, so that he can pledge them and raise money. If he accepts the proposal, you will again work to arrange it, making him understand our past and present expenses, how much we have lost and how great our needs are. You must be well informed about this, especially Boninsegni, who was there in those days. God knows how gladly and freely we would help if we could. Farewell. Florence, 14 May 1522. Giulio, Vice-Chancellor.</p>
</details>
<!-- /translations -->

[Read the letter in Italian and English](clement-1522/Reading.md) · [Printable edition (PDF)](clement-1522/Clement-1522.pdf) · [All 38 lines](clement-1522/lines.md) · [How the cipher worked](clement-1522/method.md)

## Moscow and Berlin (1921)

*[Published here 16 December 2026](https://github.com/prinz-ai/historical-ciphers/commit/349f51aaf7eaa90f2d5c1c877c0217e181db9392) · prinz and GPT-6.3 Astra*

On 2 November, Berlin asked whether Waldeck could travel to Moscow. Nine days later, Moscow appears to have replied, “Send Waldeck to Moscow urgently.” Two different keys give the same surname, **ВАЛЬДЕКА**. [The question](moscow-berlin-1921/1225.md) and [the reply](moscow-berlin-1921/9305-s.md) leave his identity open.

In [a July telegram about Wrangel’s army](moscow-berlin-1921/322.md), the signature is damaged. Starting with group six, read the first two digits of every seventh group. They spell С ПРИВЕТОМ БЕРЗИН, “Regards, Berzin.”

<!-- translations:moscow -->
**English translations**

<details>
<summary><strong>15 Feb · № 1281</strong> · A report for Dzerzhinsky about Tarnów and Odesa</summary>
<p><sub>Plaintext &nbsp;·&nbsp; <a href="moscow-berlin-1921/1281.md">In cipher</a></sub></p>
<p>Chicherin, Moscow. Radiogram No. 1281, 15 February 1921.</p>
<p><a href="moscow-berlin-1921/1281.md" title="In cipher · View the source">According to information [?worthy] of confidence, at a meeting of the Ukrainian Directory on 2 February in [?Tarnów], the agrarian-statist party pressed for supreme power to be transferred to Skoropadsky. It also sought the Entente’s consent to [?begin] military operations against Soviet Russia in mid-March and recognition of the Ukrainian People’s Republic before the League of Nations. Skoropadsky has made the corresponding appeal.</a></p>
<p><a href="moscow-berlin-1921/1281.md" title="In cipher · View the source">In January, a Ukrainian organization working to overthrow the Bolsheviks in Odesa received two million rubles from the agrarian-statist party to foment peasant uprisings in the districts of Odesa, Akkerman, Tiraspol and [?Ananiv].</a></p>
<p><a href="moscow-berlin-1921/1281.md" title="In cipher · View the source">Please pass this urgently to [?Dzerzhinsky]. Confirm receipt of the telegram urgently.</a></p>
<p>Brodowski.</p>
</details>

<details>
<summary><strong>18 Feb · № 1321</strong> · Armand Shulman and his wife</summary>
<p><sub>Plaintext &nbsp;·&nbsp; <a href="moscow-berlin-1921/1321.md">In cipher</a></sub></p>
<p>Chicherin, Moscow. Radiogram No. 1321, 18 February 1921.</p>
<p><a href="moscow-berlin-1921/1321.md" title="In cipher · View the source">[?I request] your urgent instructions concerning Armand Shulman and his wife. Stepenov.</a></p>
<p>Brodowski.</p>
</details>

<details>
<summary><strong>8 Mar · № 43</strong> · Kopp’s warning about Kronstadt</summary>
<p><sub>Plaintext &nbsp;·&nbsp; <a href="moscow-berlin-1921/43.md">In cipher</a></sub></p>
<p>Chicherin, Moscow. Radiogram No. 43, 8 March 1921.</p>
<p><a href="moscow-berlin-1921/43.md" title="In cipher · View the source">[ПЛЧО] [In] the first days of March, [about] eight destroyers and several cruisers [of the Allies] sailed [from] Copenhagen for Reval and [Kronstadt]. [Stop.]</a></p>
<p><a href="moscow-berlin-1921/43.md" title="In cipher · View the source">[They expect] [the arrival] of [some] [further] [large] vessels from other ports to [reinforce] the fleet [of the Allies] [in] the [Baltic] Sea. Stop.</a></p>
<p><a href="moscow-berlin-1921/43.md" title="In cipher · View the source">[In] [Allied] [?circles] they see this [in] [connection] [with] [events] [in] [Kronstadt]. Stop.</a></p>
<p><a href="moscow-berlin-1921/43.md" title="In cipher · View the source">Material and [?food] [support] for [Kronstadt] from [Finland] [is confirmed]. Stop. [УОТЫ]</a></p>
<p>Kopp.</p>
</details>

<details>
<summary><strong>April · Frame 885</strong> · An Allied commission and a railway through Lviv</summary>
<p><sub>Plaintext &nbsp;·&nbsp; <a href="moscow-berlin-1921/r885b.md">In cipher</a></sub></p>
<p>[Lutovinov?], Berlin.</p>
<p><a href="moscow-berlin-1921/r885b.md" title="In cipher · View the source">Urgently ascertain in detail the work of the Allied commission investigating the [?railway line] Lviv – Halych – Stanislaviv – Buchach – Zalishchyky. On the positions around Lviv and the engineering works under construction in the area. [?No.] [...]. April [?7]. Berzin.</a></p>
<p>No. [1087/S?].</p>
</details>

<details>
<summary><strong>18 Apr · Frame 1059</strong> · Three thousand pounds from Reval</summary>
<p><sub>Plaintext &nbsp;·&nbsp; <a href="moscow-berlin-1921/m156.md">In cipher</a></sub></p>
<p>Berlin. [Lutovinov?] No. [136?].</p>
<p><a href="moscow-berlin-1921/m156.md" title="In cipher · View the source">In reply to communication No. [?111], [?to Berg] [...] a telegram about handing over responsibilities. Money is being sent from Reval in the amount of three thousand pounds. 18 April. Berzin. No. 337.</a></p>
<p>No. 1704/S.</p>
</details>

<details>
<summary><strong>21 May · № 215</strong> · The reply to communication 272</summary>
<p><sub>Plaintext &nbsp;·&nbsp; <a href="moscow-berlin-1921/215.md">In cipher</a></sub></p>
<p>Plenipotentiary Lutovinov, Berlin. No. 215.</p>
<p><a href="moscow-berlin-1921/215.md" title="In cipher · View the source">In reply to communication No. 272. [It] is to be liquidated. No. 408. Berzin.</a></p>
<p>No. 2473/S.</p>
</details>

<details>
<summary><strong>21 May · Frame 951</strong> · A complete set for three districts</summary>
<p><sub>Plaintext &nbsp;·&nbsp; <a href="moscow-berlin-1921/m951.md">In cipher</a></sub></p>
<p>Plenipotentiary Lutovinov, Berlin.</p>
<p><a href="moscow-berlin-1921/m951.md" title="In cipher · View the source">In reply to communication No. 270, buy a complete set covering the first, second and third districts. 21 May. No. 420. Berzin.</a></p>
<p>23 May 1921. No. [1568/S?].</p>
</details>

<details>
<summary><strong>10 Jun · № 257</strong> · A map sample for the staff</summary>
<p><sub>Plaintext &nbsp;·&nbsp; <a href="moscow-berlin-1921/257.md">In cipher</a></sub></p>
<p>Plenipotentiary Lutovinov, Berlin. Repeat of No. 257.</p>
<p><a href="moscow-berlin-1921/257.md" title="In cipher · View the source">Send a sample of the [?half-verst map] for examination. The [?staff] refuses to take it without examining it first. 10 June. No. 248. Berzin.</a></p>
<p>No. 3593/S.</p>
</details>

<details>
<summary><strong>29 Jun · № 579</strong> · An agent travels under another name aboard the Bagdad</summary>
<p><sub>Plaintext &nbsp;·&nbsp; <a href="moscow-berlin-1921/579.md">In cipher</a></sub></p>
<p>Chicherin, Moscow. Radiogram No. 579, 29 June 1921. Solnze.</p>
<p><a href="moscow-berlin-1921/579.md" title="In cipher · View the source">On [?22] June my escort Nikita Redikurtsev left for you on the steamer Bagdad with agent Gorin, who is travelling under the name Vasily [...]. You have already been told about him in a letter. If you miss him in Petrograd, Pyotr Zimarev will bring him to you. Please notify me of his arrival. No. 34.</a></p>
<p>Brodowski.</p>
</details>

<details>
<summary><strong>30 Jun · № 589</strong> · Which army?</summary>
<p><sub>Plaintext &nbsp;·&nbsp; <a href="moscow-berlin-1921/589.md">In cipher</a></sub></p>
<p>Chicherin, Moscow. Radiogram No. 589, 30 June 1921.</p>
<p><a href="moscow-berlin-1921/589.md" title="In cipher · View the source">In reply to your No. 494, which army are you asking about? Please reply urgently. No. 35.</a></p>
<p>Brodowski.</p>
</details>

<details>
<summary><strong>6 Jul · № 314</strong> · Moscow asks Berlin to repeat a telegram</summary>
<p><sub>Plaintext &nbsp;·&nbsp; <a href="moscow-berlin-1921/314.md">In cipher</a></sub></p>
<p>Plenipotentiary Brodowski, Berlin. No. 314. Solnze.</p>
<p><a href="moscow-berlin-1921/314.md" title="In cipher · View the source">Your telegram of 29 [?June] could not be made out. Repeat it.</a></p>
<p>No. 5994/S.</p>
</details>

<details>
<summary><strong>7 Jul · № 613</strong> · The Bagdad report repeated under Kopp’s signature</summary>
<p><sub>Plaintext &nbsp;·&nbsp; <a href="moscow-berlin-1921/613.md">In cipher</a></sub></p>
<p>Chicherin, Moscow. Radiogram No. 613, 7 July 1921. Solnze.</p>
<p><a href="moscow-berlin-1921/613.md" title="In cipher · View the source">On [?22 June] my escort Nikita Redikurtsev left for you on the steamer Bagdad with agent Gorin, who is travelling under the name Vasily [...]. You have already been told about him in a letter. If you miss him in Petrograd, Pyotr Zimarev will bring him to you. Please notify me of his arrival. No. 34.</a></p>
<p>Kopp.</p>
</details>

<details>
<summary><strong>8 Jul · № 6015</strong> · Stop the books, keep the newspapers coming</summary>
<p><sub>Plaintext &nbsp;·&nbsp; <a href="moscow-berlin-1921/6015.md">In cipher</a></sub></p>
<p>Plenipotentiary Brodowski, Berlin. Solnze.</p>
<p><a href="moscow-berlin-1921/6015.md" title="In cipher · View the source">Suspend further shipments of books until further orders. Send newspapers regularly, especially those of the [?Mensheviks] and the Socialist Revolutionaries. Unshlikht.</a></p>
<p>8 July. No. 6015.</p>
</details>

<details>
<summary><strong>8 Jul · № 322</strong> · A question about Wrangel’s army and a hidden greeting</summary>
<p><sub>Plaintext &nbsp;·&nbsp; <a href="moscow-berlin-1921/322.md">In cipher</a></sub></p>
<p>Plenipotentiary Brodowski, Berlin. No. 322.</p>
<p><a href="moscow-berlin-1921/322.md" title="In cipher · View the source">[?In reply to your] No. 35. No. 4104 did not originate with us. In No. 466 we asked whether Wrangel’s army was being embarked for dispatch to the Far East. 8 July. [?No. 514]. Berzin.</a></p>
<p><em>Hidden greeting</em> · <a href="moscow-berlin-1921/322.md" title="In cipher · View the source">Regards, Berzin.</a></p>
<p>No. 4190/S.</p>
</details>

<details>
<summary><strong>8 Jul · № 325</strong> · A faster route for newspapers</summary>
<p><sub>Plaintext &nbsp;·&nbsp; <a href="moscow-berlin-1921/325.md">In cipher</a></sub></p>
<p>Plenipotentiary Brodowski, Berlin. No. 325.</p>
<p><a href="moscow-berlin-1921/325.md" title="In cipher · View the source">Stop sending by diplomatic couriers and via Reval the newspapers we receive [?much] faster by another route. 8 July. No. 515. Berzin.</a></p>
<p>No. 4191/S.</p>
</details>

<details>
<summary><strong>9 Jul · № 620</strong> · A journey to Moscow and a possible second assignment</summary>
<p><sub>Plaintext &nbsp;·&nbsp; <a href="moscow-berlin-1921/620.md">In cipher</a></sub></p>
<p>Chicherin, Moscow. Radiogram No. 620, 9 July 1921. Solnze.</p>
<p><a href="moscow-berlin-1921/620.md" title="In cipher · View the source">With Kopp’s permission and on an assignment from the trade mission, [?Tatyana Yakovlevna Rubinstein] is going to Moscow. She is thought also to have an assignment from the Mensheviks, specifically from Abramov. No. 36.</a></p>
<p>Kopp.</p>
</details>

<details>
<summary><strong>5 Oct · № 8399/S</strong> · At what rate were 2½ million rubles exchanged?</summary>
<p><sub>Plaintext &nbsp;·&nbsp; <a href="moscow-berlin-1921/8399-s.md">In cipher</a></sub></p>
<p>Plenipotentiary, Berlin.</p>
<p><a href="moscow-berlin-1921/8399-s.md" title="In cipher · View the source">Moscow, 5 October 1921.</a></p>
<p><a href="moscow-berlin-1921/8399-s.md" title="In cipher · View the source">Report [at] what rate [and into] which currencies the two and a half million [?nik.] rubles issued to [?Rakovs…] were exchanged. St[o]p.</a></p>
<p><a href="moscow-berlin-1921/8399-s.md" title="In cipher · View the source">Head [of the] Second Department, Berzin. [?No.] two six three. Stop. [11]</a></p>
<p>7 October 1921. No. 8399/S.</p>
</details>

<details>
<summary><strong>2 Nov · № 1225</strong> · May Waldeck travel to Moscow?</summary>
<p><sub>Plaintext &nbsp;·&nbsp; <a href="moscow-berlin-1921/1225.md">In cipher</a></sub></p>
<p>Chicherin, Moscow.</p>
<p><a href="moscow-berlin-1921/1225.md" title="In cipher · View the source">Please let me know urgently whether you sent Waldeck away in [June or July] and whether he may travel to Moscow.</a></p>
<p>2 November. No. 1225. Krestinsky.</p>
</details>

<details>
<summary><strong>11 Nov · № 9305/S</strong> · Send Waldeck to Moscow urgently</summary>
<p><sub>Plaintext &nbsp;·&nbsp; <a href="moscow-berlin-1921/9305-s.md">In cipher</a></sub></p>
<p>Plenipotentiary, Berlin.</p>
<p><a href="moscow-berlin-1921/9305-s.md" title="In cipher · View the source">In reply to No. [1]225. Send Waldeck to Moscow urgently. Stop. Berzin. 11 November. No. 986.</a></p>
<p>No. 9305/S.</p>
</details>
<!-- /translations -->

[All 19 telegrams in Russian and English](moscow-berlin-1921/README.md) · [Kopp on Kronstadt](moscow-berlin-1921/43.md) · [Craig Vander Galien’s keys and the additional readings](moscow-berlin-1921/method.md)

## Leopold I to Charles II (1680)

*[Published here 16 December 2026](https://github.com/prinz-ai/historical-ciphers/commit/8c81b2ed1886ee41893a6494773128a32354483a) · prinz and GPT-6.3 Astra*

On April 14, 1680, Emperor Leopold I wrote from Prague to Charles II of Spain. He wanted their representatives to exchange news about Italy. The first five numbers on [line 11](leopold-1680/lines.md) tell us where. `114 57 95 59 53` spells `EN VE NE CI A`, “in Venice.”

Near the end, `129` completes two words. Read it as ER and `CONCI[129]TO Y CON MAS ACI[129]TO` becomes *concierto y con más acierto*. Leopold wanted the two courts to act “in concert and with better judgment.”

Nine unmarked groups appear to stand for whole words or expressions. Each occurs just once in that role. One of them, `72`, could tell us whose preparations worried Leopold. [That question remains open](leopold-1680/README.md#what-remains-uncertain).

<!-- translations:leopold -->
<details>
<summary><strong>English translation</strong> · 14 April 1680</summary>
<p><sub>Plaintext &nbsp;·&nbsp; <a href="leopold-1680/README.md#english">In cipher</a></sub></p>
<p>[Abbreviated salutation]</p>
<p>I received Your Majesty’s letter of 8 February and was glad to see <a href="leopold-1680/README.md#spanish" title="In cipher · View the source">the vigilance and [?care] you devote to the affairs of Italy, [?whose] [154] … It appears that these affairs call for prompt and effective attention in view of the preparations and precautions of [72] that we fear may be directed there.</a></p>
<p><a href="leopold-1680/README.md#spanish" title="In cipher · View the source">I would be most grateful if [?Your Majesty] would instruct your [?ambassador] in Venice to inform mine, who resides in the same city, of whatever is decided and [?negotiated] in the [?matter]. Mine has a similar [?order] to communicate with him on this subject, so that with the [?information] thus obtained we may [?proceed] in concert and with better judgment and [?work together] toward the same end.</a></p>
<p><a href="leopold-1680/README.md#spanish" title="In cipher · View the source">May [?God] keep …</a> May God keep Your Majesty as I wish. Prague, 14 April. Your Majesty’s good uncle and brother, Leopold.</p>
</details>
<!-- /translations -->

[Read the letter in Spanish and English](leopold-1680/README.md) · [Illustrated reading (PDF)](leopold-1680/Leopold-1680.pdf) · [All 250 groups](leopold-1680/lines.md) · [Check the key](leopold-1680/README.md#check-the-reading)

## Hussey to Koo (1932)

*[Published here 15 December 2026](https://github.com/prinz-ai/historical-ciphers/commit/fa1e37f6392bd888ba206fd80a79428453e2aa62) · prinz and GPT-6.3 Astra*

On July 24, 1932, Harry Hussey cabled Wellington Koo from Moscow about the difficulty of seeing a Soviet official. Five consecutive entries give “much afraid of his political council.”

Four different groups begin with `LB`. The recovered letter pairs turn `LB` into `UM`, leading to four entries in the T section of Bentley’s *Complete Phrase Code*. They mean TO, TIME(S), TO-DAY and THREE.

The same private blank occurs twice where we expect a name. [Hussey’s July 23 letter points to Lev Karakhan](hussey-1932/README.md#why-karakhan). The opening and another private group near the end remain unexplained.

<!-- translations:hussey -->
<details>
<summary><strong>English reading</strong> · 24 July 1932</summary>
<p><sub>Plaintext &nbsp;·&nbsp; <a href="hussey-1932/groups.md">In cipher</a></sub></p>
<p>PHONETTE PEIPING</p>
<p><code>[FRANK]</code> <a href="hussey-1932/groups.md" title="In cipher · View the source">Telegram received, dated [no date follows]. Have delivered your message to [Karakhan?]. I have seen his secretary several times but [Karakhan?] appears to be much afraid of his political council. STOP. Promised answer 25th July as holiday to-day. [ZYUZY] THREE.</a></p>
<p><sub>The opening group FRANK remains unexplained.</sub></p>
</details>
<!-- /translations -->

[Read the telegram](hussey-1932/README.md) · [Illustrated reading (PDF)](hussey-1932/R29.pdf) · [All 30 groups](hussey-1932/groups.md) · [Recover the key](hussey-1932/README.md#check-the-reading)

## Zeschau to Seebach (1841–1843)

*[Published here 13 December 2026](https://github.com/prinz-ai/historical-ciphers/commit/0a42847158f3a24272fc19268759c0e0f8c3474e) · prinz and GPT-6.3 Astra*

Heinrich Anton von Zeschau, Saxony’s foreign minister, wrote to Albin Leo von Seebach, the Saxon envoy in St. Petersburg. We used [the same key](zeschau-seebach/evidence/key.tsv) to read two letters in French and two in German.

<!-- translations:zes -->
**English translations**

<details>
<summary><strong>18 January 1841</strong> · Coin and the prospect of peace</summary>
<p><sub>Plaintext &nbsp;·&nbsp; <a href="zeschau-seebach/letters.md#18-january-1841">In cipher</a></sub></p>
<p>No. 1. Dresden, 18 January 1841.</p>
<p>Sir, I have duly received your reports through no. 62 of last year, as well as your unnumbered letter of 27 December. I laid that letter in particular before the King, our august master. His Majesty graciously received the good wishes you laid at the foot of the throne for the New Year and assures you of his continued favour.</p>
<p><a href="zeschau-seebach/letters.md#cipher-a0" title="In cipher · View the source">I have read with interest the information in [your report] no. [60] of 16 December last on the financial and industrial condition of [Russia]. I consider your observations all the more sound because the facts and results which they discuss at length seem, in the end, to be the natural consequences of departing from the [general] principles of political economy. One seldom departs from those principles with impunity.</a></p>
<p><a href="zeschau-seebach/letters.md#cipher-a157" title="In cipher · View the source">Taken on their own, these results are simply deplorable for those who suffer from them. Yet seen [in relation] to the national policy adopted and so rigorously maintained by the [Russian government], they could also prove highly significant to the industrial [countries] that trade with [Russia],</a> <a href="zeschau-seebach/letters.md#cipher-a284" title="In cipher · View the source">[when] the highest councils of that [empire] came to see in them a need to change the system of prohibitions [pursued] up to now. One might say it has served a few private individuals more than the true and properly understood interests of the nation.</a></p>
<p><a href="zeschau-seebach/letters.md#cipher-a399" title="In cipher · View the source">Although the [ideas] now prevailing make it unlikely that such considerations will carry much weight, necessity may one day compel people to entertain them.</a></p>
<p><a href="zeschau-seebach/letters.md#cipher-a468" title="In cipher · View the source">In asking you, [sir], to study this branch of the administration and follow it with sustained attention, [I shall therefore be setting you] a most interesting task.</a></p>
<p><a href="zeschau-seebach/letters.md#cipher-a531" title="In cipher · View the source">This will put you in a position to learn of any noteworthy result that can be discerned and to communicate it in good time.</a></p>
<p><a href="zeschau-seebach/letters.md#cipher-a580" title="In cipher · View the source">For the moment I should like some information to shed light on a development I have observed with regret for some time.</a></p>
<p><a href="zeschau-seebach/letters.md#cipher-a625" title="In cipher · View the source">A large part of the coin circulating in the northern [states] of [Germany] has disappeared. There is reason to believe, indeed little room to doubt, that [Russia] is drawing this money in.</a></p>
<p><a href="zeschau-seebach/letters.md#cipher-a695" title="In cipher · View the source">But [although] this is likely, and even though the trade returns published by the [government] of [Russia] record a considerable net [inflow] of money, I should nevertheless be interested to learn the particulars.</a></p>
<p><a href="zeschau-seebach/letters.md#cipher-a778" title="In cipher · View the source">I mean to find out for certain whether the supposition that this coin [passes into] [Russia] is borne out and, if so, by what routes it gets there.</a></p>
<p><a href="zeschau-seebach/letters.md#cipher-a832" title="In cipher · View the source">I should be grateful for any reliable information you may be able to supply on this point, perhaps with the help of [our] consul.</a></p>
<p>The cabinets of Austria and Berlin, as foremost members of the German Confederation, approached the government at the Tuileries simultaneously. They wished to speak frankly about the continuing armaments in France and the positions both sides would necessarily have to take unless the French army was quickly restored to its peacetime footing. The outcome was what anyone familiar with the situation of the present French ministry could have foreseen.</p>
<p>Mr Guizot’s frankly peaceful assurances were satisfactory. Yet his reply gave too little reassurance. While condemning the previous ministry’s conduct, he declared “that, isolated as France found herself by the treaty of 15 July, she must be prepared for every eventuality, and that consequently even the conservatives insisted on bringing the army up to a strength of 489,000 men.”</p>
<p>This reply therefore prevents the governments of Germany from halting the preparations for war already prompted by France’s armaments. By next spring, it could thus be possible in a few weeks to assemble a million soldiers between the two sides on the banks of the Rhine. Yet from what we hear on all sides we can hope with some confidence that peace will be maintained, especially if it is confirmed that the Eastern Question is finally settled and the present French government escapes one of those sudden and unforeseen changes unhappily so frequent in that country,</p>
<p><a href="zeschau-seebach/letters.md#cipher-b0" title="In cipher · View the source">If this hope is fulfilled, we shall probably see new arrangements take shape very soon to bring [France] out of its isolation.</a></p>
<p><a href="zeschau-seebach/letters.md#cipher-b64" title="In cipher · View the source">Despite the anger of the [French] nation, we may suppose that the first attempt will be to renew its [alliance] with [England]. To judge from the information we have, the cabinet of St James’s would appear very eager for it to succeed and willing to make sacrifices,</a> <a href="zeschau-seebach/letters.md#cipher-b190" title="In cipher · View the source">if only to forestall another rapprochement. Although it had [long] been sought in vain, such a rapprochement would still be far from impossible. Some step toward it might well have been taken already.</a></p>
<p><a href="zeschau-seebach/letters.md#cipher-b277" title="In cipher · View the source">Should the first plan fail, as it very well might, this second arrangement could be expected to follow. Since it would also do the most to put [Germany] on the alert, [your] position, [sir], would give you special reason to redouble your vigilance and discover the principles behind it and where it might lead.</a></p>
<p><a href="zeschau-seebach/letters.md#cipher-b401" title="In cipher · View the source">Events will give me occasion to return to this subject.</a> <a href="zeschau-seebach/letters.md#cipher-b401" title="In cipher · View the source">[33 digits without a reading]</a></p>
<p>I have the honour to remain, with distinguished consideration, Sir, your very humble and very obedient servant, de Zeschau. To Monsieur de Seebach, Chamberlain to His Majesty, St Petersburg.</p>
</details>

<details>
<summary><strong>6 April 1842</strong> · Central Asia, the East Indies and two civil matters</summary>
<p><sub>Plaintext &nbsp;·&nbsp; <a href="zeschau-seebach/letters.md#6-april-1842">In cipher</a></sub></p>
<p>No. 13. Dresden, 6 April 1842.</p>
<p>Sir, I acknowledge receipt of your reports through no. 17 of 22 March <a href="zeschau-seebach/letters.md#cipher-p0" title="In cipher · View the source">of the current year, and I thank you especially for the information contained in [the one numbered] 13 of [5 March?].</a></p>
<p><a href="zeschau-seebach/letters.md#cipher-p44" title="In cipher · View the source">Anything further you can send about the peoples of Central Asia and their relations with [Russia], as well as the fears [England] must entertain for its possessions in the East Indies, will always be of particular interest to me.</a></p>
<p><a href="zeschau-seebach/letters.md#cipher-p172" title="In cipher · View the source">For the distinctive organization of the East India Company and the duration of its [unusual] relationship with [England] have often been the subject of [my] reflections.</a> <a href="zeschau-seebach/letters.md#cipher-p172" title="In cipher · View the source">[17 digits without a reading]</a></p>
<p>Referring to the correspondence about the estate of Titular Councillor Frédéric Kühnel, who died in Moscow, and especially to the observation in my dispatch of 29 November last, I write to inform you that the deceased’s nephews have sent the Ministry of Foreign Affairs proof of their right to receive their share. He left them two thirds of his estate after deduction of the legacies under his will. I expect these documents to be needed here when the proceeds reach us for distribution to the heirs mentioned and to the community of Dippoldiswalde, named heir to the remaining third. I shall therefore send them to you only if they prove indispensable to you.</p>
<p>In response to the request from the widow of Count d’Oertzen, which you enclosed with your report no. 12 of 21 February this year, I have obtained and enclose the requested death certificate of the late Count d’Oertzen. The chancery of the Ministry of Ecclesiastical Affairs has charged 16 [Neugroschen] for certifying it.</p>
<p>I have the honour to remain, with distinguished consideration, Sir, your very humble and obedient servant, de Zeschau. To Chamberlain de Seebach, Minister Resident at St Petersburg.</p>
</details>

<details>
<summary><strong>13 June 1842</strong> · Custody of the legation archive</summary>
<p><sub>Plaintext &nbsp;·&nbsp; <a href="zeschau-seebach/letters.md#13-june-1842">In cipher</a></sub></p>
<p>No. 18. Dresden, 13 June 1842.</p>
<p>Most esteemed Sir and Chamberlain, His Majesty the King, our most gracious sovereign, having received a humble report on the request you addressed to me on the 4th of this month, has graciously granted you four months’ leave for a visit to the baths, beginning on 1 August of this year.</p>
<p>It gives me pleasure to inform you of this gracious decision. I have the following observations on the arrangements to be made for your absence. It seems advisable to handle business arising in the meantime in three ways.</p>
<p>a. In particularly important cases, by direct correspondence between the two ministers for foreign affairs.</p>
<p>b. For ordinary communications, through the Imperial Russian legation here [in Dresden].</p>
<p>c. For private matters requiring attention there [in St Petersburg], through the Royal Consul, Mr Gütschow.</p>
<p>Accordingly, in the official note by which, before your departure, you inform Vice Chancellor Count von Nesselrode of the leave graciously granted you, you will also ask His Excellency to approve this division of business for the duration of your absence from your post. Once consent has been obtained, be sure to introduce and warmly recommend Consul Gütschow both to the Vice Chancellor and to those whose assistance he may need in carrying out the business entrusted to him.</p>
<p><a href="zeschau-seebach/letters.md#cipher-j0" title="In cipher · View the source">As for the legation archive, first pack in a sturdy chest all [dispatches from the ministry?] and drafts of reports that do not belong to the files on private matters, together with the cipher, the register and anything else that may need to be set apart for confidential handling.</a></p>
<p><a href="zeschau-seebach/letters.md#cipher-j145" title="In cipher · View the source">Close the chest securely, tie it up, seal and mark it, then entrust it for safekeeping to a friendly legation there representing one of the middle-ranking German states.</a></p>
<p><a href="zeschau-seebach/letters.md#cipher-j241" title="In cipher · View the source">Send the original receipt issued by that legation [back here].</a></p>
<p><a href="zeschau-seebach/letters.md#cipher-j283" title="In cipher · View the source">As for all the other legation files, books, supplies and so forth, [you will]</a> <a href="zeschau-seebach/letters.md#cipher-j283" title="In cipher · View the source">[60 digits without a reading]</a> entrust them to Consul Gütschow by official letter and a detailed inventory to be drawn up of the items — a duplicate of which must likewise be sent here — and, in the detailed instructions you give him on preparing and forwarding reports and on the conduct of business generally, make particularly sure that he always keeps the files belonging to the legation archive complete and separate from the consular files, and that he accordingly maintains a separate register of them.</p>
<p>With the highest esteem I have the honour to remain your most devoted servant, [Zeschau]. To Chamberlain von Seebach, St Petersburg.</p>
</details>

<details>
<summary><strong>26 October 1843</strong> · News from Greece</summary>
<p><sub>Plaintext &nbsp;·&nbsp; <a href="zeschau-seebach/letters.md#26-october-1843">In cipher</a></sub></p>
<p>No. 17. Dresden, 26 October 1843.</p>
<p>Most esteemed Sir and Chamberlain, referring to your report no. 13 of 4 August this year and returning its three enclosures, I authorize the Royal Legation to issue a certificate of protection to Friedrich Gottlob Engelhardt, a native of Leisnig, presently employed as a foreman at a cloth factory in [Ciechanowiec]. I leave the further arrangements to you.</p>
<p>In also acknowledging receipt of your reports nos. 21 and 22 of the 16th and 17th of this month, <a href="zeschau-seebach/letters.md#cipher-o0" title="In cipher · View the source">and expressing the hope that you will succeed in gathering reliable information about how recent events in Greece are viewed there and in reporting it back,</a> <a href="zeschau-seebach/letters.md#cipher-o0" title="In cipher · View the source">[9 digits without a reading]</a> I have the honour to remain, with the highest esteem, your most devoted servant, [v. Zeschau]. Postscript follows. To the Royal Minister Resident, Chamberlain von Seebach, Petersburg.</p>
<p>I inform you at the same time that the petition enclosed with your above-mentioned report no. 13, from Johann Georg Kumpf of Poltava, who is said to be a native of Ilmenau, has been sent to the grand ducal government of Weimar, to which it was addressed, with the suggestion that it reply directly. As in the letter, [v. Zeschau].</p>
</details>
<!-- /translations -->

Zeschau’s June packing list includes `796 43 86 09 593`. Here, `09` repeats the preceding letter or syllable.

[![796 gives ch, 43 gives i, 86 gives f, 09 repeats f, and 593 gives re. Together they spell Chiffre.](chiffre.svg)](zeschau-seebach/letters.md#cipher-j0)

Seebach was to put the *Chiffre*, the cipher itself, in a chest, leave it with a friendly legation and send Zeschau [the original receipt](zeschau-seebach/letters.md#cipher-j241).

Our transcription of the January letter broke off at *revenir sur ce su…* Assuming the last word was *sujet*, we listed [five ways to encrypt *jet*](zeschau-seebach/README.md#a-check-across-a-page-break), including `430111`. A clearer scan later showed that the next page began with exactly those six digits.

We have yet to decipher [the final 33 digits of the January letter and the final 60 of the June letter](zeschau-seebach/evidence/NOTES.md#remaining-gaps). Compare [the literal readings](zeschau-seebach/evidence/lines.tsv) with [our reconstructions](zeschau-seebach/evidence/changes.txt).

[All four letters with English translations](zeschau-seebach/letters.md) · [PDF](zeschau-seebach/Zeschau-Four-Letters.pdf) · [Eight worked examples](zeschau-seebach/Zeschau-Excerpts.pdf) · [How we deciphered them](zeschau-seebach/README.md#how-we-read-the-numbers)

## Machaín to Godoi (1878)

*[Announced 17 November 2026](https://x.com/i/status/2122757694771900527) · prinz and GPT-6.2 Astra*

On August 8, 1878, Raymundo Machaín wrote to Juan Silvano Godoi from Montevideo. He wrote *Ayer llegó* (“Yesterday … arrived”) in plain Spanish, then switched to cipher for five signs. They spell **Bravo**.

We had no key. From the surrounding Spanish, Astra suggested *lista* (list), *instrucciones* (instructions) and *factura* (invoice). The key consisted of five shifts, `−7 −11 +13 +8 +4`. Machaín started over with −7 at the beginning of each word.

<!-- translations:machain -->
<details>
<summary><strong>English translation</strong> · 8 August 1878</summary>
<p><sub>Plaintext &nbsp;·&nbsp; <a href="machain/letter.md">In cipher</a></sub></p>
<p>Montevideo, 8 August 1878. Don Juan S. Godoi, Buenos Aires.</p>
<p>Dear friend,</p>
<p><a href="machain/letter.md#page-1" title="In cipher · View the source">Bravo</a> arrived yesterday. I went to see him. He asked me for an itemized account of the <a href="machain/letter.md#page-1" title="In cipher · View the source">invoice</a>. I told him everything there was and came out of it well, thanks to his showing me a <a href="machain/letter.md#page-1" title="In cipher · View the source">complete and accurate list</a>. He offered me money to dispatch <a href="machain/letter.md#page-1" title="In cipher · View the source">the [steamer]</a> and <a href="machain/letter.md#page-1" title="In cipher · View the source">pay the crew</a>.</p>
<p>Naturally, I thought he knew all about it, so I went to see <a href="machain/letter.md#page-1" title="In cipher · View the source">Brown</a> to have him come to an understanding with him. They did speak and agreed to settle everything today. Today we went to see him and he told us that <a href="machain/letter.md#page-1" title="In cipher · View the source">the firm of Folle was unwilling to take charge</a> without first receiving <a href="machain/letter.md#page-1" title="In cipher · View the source">formal instructions</a> and that he was leaving today to settle everything there.</p>
<p>He also told me to leave everything in the Englishman’s hands and go with him to your city. The Englishman overheard this and asked why I should go away when I had work to do here. I too think I ought to settle all my own affairs and those of the company before I go.</p>
<p>As you can see, I have been unable to do anything useful because I know too little about the matter. You know me and what I am capable of. You must give me instructions so that I can act with confidence, for otherwise I risk doing some harm. Until now I have never asked what was going on. I have confined myself to doing as you instructed. You have proof of that. But in my present circumstances it would be very much in the interests of the cause for me to be told how far I may go in my talks with the person or persons you authorize to take charge of what I have in my possession.</p>
<p>Otherwise I shall find myself in a very awkward position again when, as happened yesterday, I have to deal with someone whose powers I cannot gauge. All I ask is to be told what I am to do.</p>
<p><a href="machain/letter.md#page-2" title="In cipher · View the source">Brown is afraid Bravo will play us a dirty trick</a>, which is why he did not want him to take charge of everything. He does not want to share with another man the pear he has brought to ripeness. He will undertake what <a href="machain/letter.md#page-2" title="In cipher · View the source">Bravo</a> does not dare to do.</p>
<p>I received Nicanor’s letter. I shall do as he says about the [vouchers]. As for the steamer, I shall send it as soon as I can.</p>
<p><a href="machain/letter.md#page-2" title="In cipher · View the source">Brown wants everything put in his name so that he will have the right to claim it back if they try to take it away.</a></p>
<p>Aramburu has just been to see me. He asked me (damn his curiosity!) what was going on. I told him, “Everything was ready, but somebody had to talk, and so all is lost.” He then told me he had known for some time that they would prevent us from loading the shipment. He had told the Englishman as much, but the Englishman had paid no attention.</p>
<p>He has asked me to send him on the steamer a [little dog] I had promised [Benito]. I think it is an excuse to find out when the ironclad sails.</p>
<p>I am staying here to see about sending the steamer and to let you know of any news.</p>
<p>The Englishman says that what must be done is for <a href="machain/letter.md#page-3" title="In cipher · View the source">an English firm to take charge of the goods on deposit so as to be able to make a claim if they are taken away. I shall send the rest.</a></p>
<p>Nicanor understands this. I write this way because I do not feel confident, and I do not want to do anything that might hinder the progress of our business.</p>
<p>If you have any newspapers from Asunción, please send me one to help pass the time. My warm regards to all my friends. I am not writing to Nicanor because he is carrying this letter and I have nothing particular to tell him.</p>
<p>With that, I send you my greetings as your friend and ask you to put your trust in me.</p>
<p>Raymundo Machaín</p>
<p>I saw the letter you wrote to Nicanor. Remember what I told you the very day I saw <a href="machain/letter.md#page-3" title="In cipher · View the source">[Sosa?]</a> in your city.</p>
<p>I enclose a letter for Nicanor. I received it very late yesterday, which is why I did not send it on to you. Farewell.</p>
</details>
<!-- /translations -->

[Read the letter in Spanish and English](machain/letter.md) · [Why *factura* tells us more than *lista*](machain/README.md#where-the-key-starts-over) · [Manuscript at UC Riverside](https://calisphere.org/item/ark:/86086/n2794480/)

## The Desportes letters (1593)

*[Announced 2 October 2026](https://x.com/i/status/2106067480326119726) · [prinz and GPT-6 Astra](desportes/README.md#the-archived-edition)*

On July 22, 1593, three days before Henry IV converted to Catholicism, Thibault Desportes, secretary to the Duke of Mayenne, wrote two letters from Paris.

- [To Girolamo Frachetta](desportes/frachetta.md) · After explaining why he cannot arrange Frachetta’s pension, Desportes mentions Henry’s conversion and the withdrawal of `5ᶜ mil escus`. The superscript *c* stands for hundreds, so the sum was [500,000 écus](desportes/notes.md#a-tiny-raised-c-half-a-million-écus). He does not name the recipient.
- [To Pietro Aldobrandini](desportes/aldobrandini.md), the pope’s nephew · Mayenne would accept Guise as king of France if someone could explain how to defend him.

S. Tomokiyo had already reconstructed the key, but each ordinary symbol can represent [either of two letters](desportes/README.md#one-sign-two-possible-letters).

The seven signs after *nostre docteur* (“our doctor”) can spell GRATIAN or GENTIAN. I favor GRATIAN because Desportes says the doctor “played his part better than any of the others,” and [a theatrical woodcut](desportes/notes.md#who-played-the-part) shows a character labeled DOCTOR GRATIAN. The doctor’s identity remains uncertain.

<!-- translations:desportes -->
**English translations**

<details>
<summary><strong>To Girolamo Frachetta</strong> · 22 July 1593</summary>
<p><sub>Plaintext &nbsp;·&nbsp; <a href="desportes/frachetta.md">In cipher</a></sub></p>
<p><a href="desportes/frachetta.md#french-by-manuscript-line" title="In cipher · View the source">Our intentions were good, and our strength quite great enough to make them succeed; but the question was whether we could hold out in the long run. That is what made us stay quiet. Meanwhile, our friends have shown themselves not merely neutral, but outright enemies, doing what they could to bring about the ruin of the friend of the man at the college—and yours.</a></p>
<p><a href="desportes/frachetta.md#french-by-manuscript-line" title="In cipher · View the source">They have spared nothing, putting forward now one candidate, now another, backed by our Doctor Gratian, who has played his part better than any of the others. He has gone so far as to stake his master’s authority on it, indeed to compromise him and do him much harm.</a></p>
<p><a href="desportes/frachetta.md#french-by-manuscript-line" title="In cipher · View the source">Had our uncle been willing to speak as he promised the man who went to see him, and had the man of La Chesne given assurances beyond mere words, we would have plunged into it headlong. But believe me, there is no little cause for thought.</a></p>
<p>The man who is far away speaks of it like a blind man speaking of colours. <a href="desportes/frachetta.md#french-by-manuscript-line" title="In cipher · View the source">The best that could be done was to secure protection and gain time. It was not done. We needed the truce. The monarch and his people were so imprudent that he had made no preparations, or at least so little that the humblest gentleman would have done more in a private quarrel. And on your side, the dismissal carried out by your auditor was another fine deed.</a></p>
<p><a href="desportes/frachetta.md#french-by-manuscript-line" title="In cipher · View the source">I want to believe what you write to me, that nothing has changed. Yet it is a strange business that our Poquinteste has brought us nothing specific, that people have told us whatever they pleased, and that it has been nothing but the most extravagant words. Even had I thought I would lose everything, indeed be deprived of paradise, I would have gone much further.</a></p>
<p><a href="desportes/frachetta.md#french-by-manuscript-line" title="In cipher · View the source">To toil, to ruin oneself, to do everything possible—so much so that without our prudence things would not last an hour—and to be rewarded by having one’s ruin contrived! I would not be so charitable, I confess. If our friend at the college would speak about it to the man of La Chesne, he would infinitely oblige our friend, who is wholly his.</a></p>
<p><a href="desportes/frachetta.md#french-by-manuscript-line" title="In cipher · View the source">As for your pension, it cannot be arranged, since no one contributes to it except the prelate to whom the item of revenue is assigned, and this is no time to take anything from him. That has been your misfortune and mine. Take heart: other opportunities will arise. I believe we shall have the truce within a few days. The journey of [Gondi] has been more pernicious than anything in the world.</a></p>
<p><a href="desportes/frachetta.md#french-by-manuscript-line" title="In cipher · View the source">It has brought about Navarre’s change of religion and the withdrawal of</a> five hundred <a href="desportes/frachetta.md#french-by-manuscript-line" title="In cipher · View the source">thousand écus. Their party would have been ruined without that change. Our legate has done what he could to shield the Spaniard. He has embraced their cause with such ardour that he has neglected his master’s service, even failing to have a single one of our briefs delivered, though they would have been enormously useful. But that was not what he wanted; on the contrary, he wanted to hasten the dismemberment of our State.</a></p>
<p><a href="desportes/frachetta.md#french-by-manuscript-line" title="In cipher · View the source">From the letter to His Holiness you will learn the true general state of our affairs.</a> I kiss your hands and pray that God grant you prosperity and a long life.</p>
<p>Paris, [22] July 1593.<br>Your humble servant.<br>[Subscription flourish; no alphabetic expansion assigned.]</p>
</details>

<details>
<summary><strong>To Pietro Aldobrandini</strong> · 22 July 1593</summary>
<p><sub>Plaintext &nbsp;·&nbsp; <a href="desportes/aldobrandini.md">In cipher</a></sub></p>
<p>If I have not written to His Holiness and to Your Most Illustrious Lordship as often as duty commands, two things have prevented me. The first is that it is difficult to tell the truth without someone among them finding his interests affected. The other is that affairs are handled by so many hands, with such different passions, that we are in such uncertainty that our destruction seems inevitable. The prospect of our loss could not fail to cause His Holiness extreme displeasure, and I shall avoid, as far as I can, being the bearer of bad news. Thus I had resolved to write no more to him or to Your Most Illustrious Lordship, had your letter of 1 June not assured me that His Holiness had welcomed the very particular account I ventured to give him of events here, and my freely telling him what I thought of them.</p>
<p>Although many new things have happened since my letters, Your Lordship will find that in fact I was not mistaken, and that people would not remedy matters in time, either when I was over there or since. In the end, unless God intervenes, I see the cause of the Catholic religion in this kingdom in a bad way, for several reasons I could tell Your Most Illustrious Lordship, beyond what I explain to His Holiness on the subject. Moreover, everything he is told by those who have exercised that ministry here for the Holy See seems to be treated as so many oracles, leaving no credit for the truth—which will now be found to be as I have always stated it, <a href="desportes/aldobrandini.md#folio-186" title="In cipher · View the source">at the risk of my head. From Monsieur Mateouci</a> down to the present state of things, <a href="desportes/aldobrandini.md#folio-186" title="In cipher · View the source">they alone have brought more ruin to affairs than the enemies have, so full have they been of I know not what</a> that does not suit us, or of little experience of our dispositions, and of passion.</p>
<p><a href="desportes/aldobrandini.md#folio-186" title="In cipher · View the source">And if I have put anything forward in the account I am giving His Holiness about the conduct of the said Mateuci, the slightest letter anyone</a> might write to me will always bring me to appear wherever they wish, to maintain it to his face. <a href="desportes/aldobrandini.md#folio-186" title="In cipher · View the source">As for Monsieur de Malvoisie, I was not there when he and Mayenne fell into discord. Nevertheless, the legate’s nephew has complained to me of it; besides, it is</a> difficult to contradict a general report.</p>
<p><a href="desportes/aldobrandini.md#folio-186" title="In cipher · View the source">Your Lordship can also consider for yourself that the King of Spain’s army has done nothing but remain on the frontier, bringing disgrace upon so great a monarch, and has withdrawn merely at a rumour that Navarre was coming to seek it out. Furthermore, the legate, without any consideration whatever, wants us to proceed to the election of a king just when the enemy is beginning to win the voices of many who were his enemies, through his appearance of wishing to become Catholic, and is to attend Mass on Sunday.</a></p>
<p><a href="desportes/aldobrandini.md#folio-186" title="In cipher · View the source">Having nothing with which to resist him except promises by which we have been so often deceived, we would need many deeds before we could be made to reject the prospect of peace. It will be no small achievement if we temper it into a truce. Everyone is tired of being a laughingstock to all Christendom, and of seeing themselves abandoned, only to end by breathing their last. As for promises, our enemies are not without them: they offer to show letters from Your Most Illustrious Lordship concerning his reception if he becomes Catholic.</a></p>
<p><a href="desportes/aldobrandini.md#folio-186" title="In cipher · View the source">The Holy See is weary of continuing its expenditure, which one may say amounted to something during the pontificate of Pope Gregory. But since then it would have been better for it had we been denied all hope of aid outright, so that we might take a definite resolution. Let Your Most Illustrious Lordship only remember how insistently I asked for a member of the House of Bourbon, and the refusal I received; then for the Infanta’s marriage to one of our princes. I was refused outright, the matter being referred to the legate and the Duke of Feria.</a></p>
<p><a href="desportes/aldobrandini.md#folio-186" title="In cipher · View the source">I think I made it quite clear that we would never hazard our religion, honours and lives without firmer assurances, and unless His Holiness spoke more plainly. We want assurances from him alone, as the party most concerned; otherwise we should not be in a position to do better in future than in the past. I would have been very imprudent not to act otherwise, knowing the Spaniards as I do. That made me reject the candidate proposed to me by His Holiness, who in truth would have been the best; but one needed a clear and certain prospect. Even if my master had been willing to let himself be drawn into it, no one would have resisted him more than I. And where would he be now?</a></p>
<p><a href="desportes/aldobrandini.md#folio-186" title="In cipher · View the source">The enemies still offer to show a letter from His Holiness to the legate, instructing him to do nothing to the prejudice of the House of Bourbon, against the fundamental laws of the kingdom, or against the Catholics who support Navarre—something very contrary to so many assurances made to me. I have said it, and shall say it until I die: if harm comes of it, people have willed it so. We have not failed to point out everything possible, having no passion other than religion.</a></p>
<p><a href="desportes/aldobrandini.md#folio-186" title="In cipher · View the source">Yet we remain amid these uncertainties while the others take advantage of the opportunity. Are they not doing well? For all our pains I still expect a world of reproaches, all falling upon Mayenne, who does more than he ought without any fear; for honour is worth more than all the appearances sought by most men, and the end will crown the work. For, at a time when everyone is banded together to tear apart our State—which would then bring the ruin of Christendom—abandoned by everyone, all his warnings disregarded, and mocked over them by people who, apart from being ministers of a great prince, would not be above the rank or of too good a family to serve as servants, he takes heart against every kind of tempest. He works to provide the supreme and sole remedy, his presence, to prevent the imminent fall of the State and religion.</a></p>
<p><a href="desportes/aldobrandini.md#folio-186v" title="In cipher · View the source">There can be no doubt that some will wish, as is their custom, to cover their malice with a world of falsehoods. But if their design has been made vain, there is no lack of people able to write good defences. They will make the shame people would cast upon faces marked only by honour and magnanimity fall back upon its authors. Would to God that His Holiness knew as I do how his ministers have behaved, their self-interest, and that of those who present themselves as nothing but religious, when there is only pure ambition, all too evident despite countless protestations to the contrary. There would have been no means of answering for it had the legate not intervened, in a matter in which His Holiness’s honour has been greatly implicated.</a></p>
<p><a href="desportes/aldobrandini.md#folio-186v" title="In cipher · View the source">I speak of these affairs to Your Most Illustrious Lordship at great length. Indeed, if I did not fear importuning you,</a> there would be enough to fill eight times as much paper. To avoid being too tedious, I shall say that <a href="desportes/aldobrandini.md#folio-186v" title="In cipher · View the source">if you knew, as I do, the artifice of our friends, what they have and do, their weakness, how the legate has shown himself their partisan in tearing apart our poor State to the detriment of the Holy See’s honour, and a world of other things, you would marvel a thousand times over at Mayenne’s patience.</a></p>
<p><a href="desportes/aldobrandini.md#folio-186v" title="In cipher · View the source">That patience has extended even to being willing to accept Monsieur Guise as king, provided they showed him how he could be defended. But they want us to believe mere words, as though there were any prospect of giving further trust to people who have never shown us any, and whose guiding principle is to deceive us.</a></p>
<p><a href="desportes/aldobrandini.md#folio-186v" title="In cipher · View the source">Perhaps you will even find it strange that I have drawn your attention to the two points the enemies are circulating, both about His Holiness’s letter and about yours in</a> particular. But it seems to me right that Your Lordship should know everything, so that you can provide for it. It is true, as I have declared often enough, that if <a href="desportes/aldobrandini.md#folio-186v" title="In cipher · View the source">His Holiness is pleased to communicate his intentions for Mayenne through me, without interposing the legate, Mayenne will take only His Holiness’s commands as his rule.</a></p>
<p><a href="desportes/aldobrandini.md#folio-186v" title="In cipher · View the source">Besides, things have reached such a pass between them that, were it not for respect for His Holiness, the legate would no longer play for so long at Mayenne’s expense, or with the ruin of everyone in his household. Indeed, he has been so disrespectful that he has made him fear being in His Holiness’s disfavour. Everyone nevertheless thinks this is a device to achieve his designs and oblige the Spaniard, which has always been his principal aim.</a></p>
<p>Most Illustrious Lord,<br>I most humbly beseech the Creator to grant Your Most Illustrious Lordship a very happy and very long life. Paris, [22] July 1593.<br>D. V. S. I.<br>Your very humble and very obedient servant,<br>Desportes.</p>
</details>
<!-- /translations -->

[Letters and method](desportes/README.md) · [Word signs](desportes/word-signs.md) · [Interactive French and English edition](https://prinzai.com/desportes-1593/)

## German radio intercepts (1918)

*prinz and GPT-6 Astra*

I found these messages on [Klaus Schmeh’s list of unsolved WWI cryptograms](https://scienceblogs.de/klausis-krypto-kolumne/unsolved-adfxvx-messages-from-world-war-i/). Both keys had already been published.

**[RICHI-240 · The Alpine Corps and Versecz](1918-radio/richi-240.md)** · *[Announced 19 September 2026](https://www.prinzai.com/p/another-wwi-german-radio-cipher-falls)*

The header specifies 240 characters, of which [only 220 survive](1918-radio/richi-240.txt). Where did the missing 20 belong?

Leaving a gap after the fourth line yielded `ALPEN_ORPS` (Alpine Corps). With [Astra’s proposed insertion](1918-radio/richi-240.md#twenty-missing-symbols), the message ends with `VERSECZ VON SERBEN BESETZT` (“Versecz occupied by the Serbs”). [The order of two division numbers](1918-radio/richi-240.md#which-divisions) remains uncertain.

<!-- translations:richi240 -->
<details>
<summary><strong>English translation</strong> · RICHI-240</summary>
<p><sub>Plaintext &nbsp;·&nbsp; <a href="1918-radio/richi-240.md#reading">In cipher</a></sub></p>
<p>LP from ZÖN. 10 November 1918, 11.05 p.m. Part 1 of 3. RICHI-240.</p>
<p><a href="1918-radio/richi-240.md#reading" title="In cipher · View the source">To Supreme Army Command. 11th Army. Alpine Corps in the Peterreve–Verbasz area. [217th and 219th Divisions and 6th Reserve Division] on the Nagybecskerek–Versec line. Versec occupied by Serbian forces.</a></p>
</details>
<!-- /translations -->

**[RICHI-170 · An English cruiser at Sevastopol](1918-radio/richi-170.md)** · *[Announced 17 September 2026](https://www.prinzai.com/p/gpt-6-astra-solves-a-wwi-german-radio)*

Astra used the keyword `TRUPPENVERSCHIEBUNG` to decipher a message intercepted on November 27, 1918. What puzzles me is that J. Rives Childs dates the key’s introduction to around December 9, nearly two weeks later.

Our reading gave `S4STEN` for the date an English cruiser arrived at Sevastopol. Astra checked [the log of HMS *Canterbury*](https://www.naval-history.net/OWShips-WW1-06-HMS_Canterbury.htm). It records the cruiser’s arrival on November 24 and confirms that an Allied squadron followed on the 26th.

<!-- translations:richi170 -->
<details>
<summary><strong>English translation</strong> · RICHI-170</summary>
<p><sub>Plaintext &nbsp;·&nbsp; <a href="1918-radio/richi-170.md#reading">In cipher</a></sub></p>
<p>LP from NKJ. SSD. LP from ASO for the Admiral and Supreme Army Command. 20.30. RICHI-170.</p>
<p><a href="1918-radio/richi-170.md#reading" title="In cipher · View the source">An English cruiser arrived at Sevastopol on the [24th]. An Allied squadron follows on the 26th.</a></p>
<p>BMK 10534. NKJ 724. MR. Telegram dated 24 November.</p>
</details>
<!-- /translations -->

[How ADFGVX worked](1918-radio/README.md) · [My original posts on both messages](https://prinzai.com/history-lab/wwi-german-radio-messages/)

## Check the readings

Run `python3 verify.py` from the repository root with Python 3.9 or later. No additional packages are required.

The check also compares the 34 English panels with their source editions. After editing a translation, run `python3 translations.py --write` to refresh the panels.

The scripts check [Pauncefote’s 120 digits](pauncefote-1890/verify.py), [Torcy's 690 groups](torcy-1710/verify.py), [1,173 groups in Hellen's two reports](hellen-1756/verify.py), [1,104 positions in Giulio's letter](clement-1522/verify.py), [19 Moscow–Berlin telegrams](moscow-berlin-1921/verify.py), [all 250 groups in Leopold's letter](leopold-1680/verify.py), [the 29 groups after FRANK](hussey-1932/verify.py) and [all 118 lines of Desportes](desportes/verify.py). They also [group Zeschau's 5,703 digits and apply the key](zeschau-seebach/verify.py) and [decipher and re-encrypt both radio messages](1918-radio/verify.py).


## How to check and cite

Use each entry's linked sources, working files and uncertainty notes to assess its reading. These readings were made with AI assistance; the contributors are named with the entries.

For a citation, name the item and its archival source as given in the entry, and link to a specific commit of this repository so the version can be recovered. Check archive terms before reusing scans.

For the verification scripts, see [Check the readings](#check-the-readings).
