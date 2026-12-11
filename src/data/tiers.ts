export type Item = { name: string; desc: string };
export type Tier = {
  id: string; level: number; name: string; price: number; color: 'ice' | 'gold' | 'red';
  pitch: string; forWho: string; badge?: string; includesPrev?: string; items: Item[];
};

export const TIERS: Tier[] = [
  {
    id: 'merch-table-method', level: 1, name: 'The Merch Table Method', price: 297, color: 'ice',
    pitch: 'Sell frozen chicken out of foam coolers at the merch table, right next to the shirts.',
    forWho: 'Bands with a merch table, a crowd, and a cooler with nothing in it.',
    items: [
      { name: 'Cooler Wrap Kit', desc: 'Printable decals that turn any foam cooler into a storefront. "ASK ME ABOUT THE CHICKEN" in four sizes.' },
      { name: 'The 47-Second Fillet Break', desc: 'A word-for-word mid-set pitch, timed to fit between song six and song seven.' },
      { name: 'Merch Bundle Playbook', desc: 'Shirt plus box. Vinyl plus box. The "I Saw Them Live & Bought Poultry" tee, print-ready. Merch your audience will love.' },
      { name: 'Ice Route Planner', desc: 'Tour routing built around the nearest gas station that sells bagged ice.' },
      { name: 'Thaw-Time Tracker', desc: 'The spreadsheet that answers the only question that matters on a nine-hour drive: how long has it been out?' },
      { name: 'Liner Notes Funnel', desc: 'QR codes for your album art, stickers and setlist that go straight to the chicken.' },
      { name: 'Cold Chain Certified™ Badge', desc: 'A laminated badge for your mic stand. Fans trust the badge.' },
      { name: 'Cold Truths, for life', desc: "Will's newsletter for musicians who sell protein." },
    ],
  },
  {
    id: 'meet-greet-and-eat', level: 2, name: 'Meet, Greet & Eat', price: 997, color: 'gold', badge: 'Most popular',
    pitch: 'Host paid VIP meet-and-greets that serve your own brand of frozen chicken. Premium tickets in, premium protein out.',
    forWho: 'Bands ready to monetize the hour before doors.',
    includesPrev: 'Everything in The Merch Table Method, plus:',
    items: [
      { name: 'VIP Ticket Templates', desc: 'Three VIP tiers, including the front-row "Breast Seats" package.' },
      { name: 'Signed Box Program', desc: 'How to autograph a frozen box so it sells for three times retail. Sharpie selection guide included.' },
      { name: 'Chest Freezer Photo Op Kit', desc: 'Backdrop, lighting and lid-open timing for the photo every fan will post.' },
      { name: 'Backstage Tasting Script', desc: 'Exactly what to say while it thaws.' },
      { name: 'The Encore Upsell', desc: 'The last-call offer before the house lights come up.' },
      { name: 'Green Room Rider Addendum', desc: '"Venue to provide one (1) chest freezer." Copy, paste, send to every promoter.' },
      { name: 'Setlist Sync', desc: 'Reorder your set so the slow songs land during peak buying windows.' },
      { name: 'Roadie-to-Rep Plan', desc: 'Turn your crew into commissioned sales staff.' },
    ],
  },
  {
    id: 'fillet-of-the-month-club', level: 3, name: 'Fillet of the Month Club', price: 4997, color: 'red', badge: 'Limited to 5 bands',
    pitch: 'Set up a frozen-food subscription for your audience and turn one-night fans into monthly revenue.',
    forWho: 'Bands who want their fans to think of them every time they open the freezer.',
    includesPrev: 'Everything in Levels 1 and 2, plus:',
    items: [
      { name: 'Subscription Setup', desc: 'Recurring frozen shipments that follow your tour dates. When you play their town, their box arrives.' },
      { name: 'B-Side Box Codes', desc: 'A download code printed inside every box. Fans buy the chicken to hear the deep cuts.' },
      { name: 'Private Label', desc: 'Your band name on the box: "[Your Band] Premium Tenders."' },
      { name: 'Freezer Burn Mastermind', desc: 'A monthly group call with Will and the rest of the cohort.' },
      { name: 'Van Conversion Worksheet', desc: 'Inverter wattage vs. chest freezer vs. your amp. Something has to go.' },
      { name: 'Opening Act Affiliate Program', desc: 'The support act sells your chicken. You keep 20%.' },
      { name: 'Fan-Funded Freezer', desc: 'Crowdfund your cold storage. Backers get their name on the lid.' },
      { name: 'Feed the Pit', desc: 'A community program that looks like charity and works like sampling.' },
    ],
  },
];

export const money = (n: number) => '$' + n.toLocaleString('en-US');
