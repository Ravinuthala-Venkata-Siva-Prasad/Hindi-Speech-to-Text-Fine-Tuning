# *हिंदी* &mdash; Hindi (`hi`)

This datasheet is for cv-corpus-28.0-2026-12-04 of the Mozilla Common Voice *Scripted Speech* dataset for Hindi [हिंदी - `hi`]. The dataset contains 19118 clips representing 26.84 hours of recorded speech (15.33 hours validated) from 491 speakers, recorded from a text corpus of 42,170 sentences.

## Language

### Accents

| Code | Accent | Clips | Speakers |
|---|---|---|---|
| - |  | 2,967 (15.5%) | 43 (8.8%) |

## Demographic information

The dataset includes the following self-declared age and gender distributions. A coverage summary is shown below each table.

### Gender

Self-declared gender information. The table shows clip and speaker counts with percentages. Speakers who did not declare a gender are listed as Unspecified. A dash (-) indicates zero.

| Code | Gender | Clips | Speakers |
|---|---|---|---|
| male_masculine | Male, masculine | 9,515 (49.8%) | 129 (26.3%) |
| female_feminine | Female, feminine | 576 (3.0%) | 22 (4.5%) |
| transgender | Transgender | - | - |
| non-binary | Non-binary | - | - |
| do_not_wish_to_say | Prefer not to say | - | - |
| - | Unspecified | 9,027 (47.2%) | 354 (72.1%) |

*Gender declared: 10,091 of 19,118 clips (52.8%), 137 of 491 speakers (27.9%)*

### Age

Self-declared age information. The table shows clip and speaker counts with percentages. Speakers who did not declare an age are listed as Unspecified. A dash (-) indicates zero.

| Code | Age | Clips | Speakers |
|---|---|---|---|
| teens | Teens | 184 (1.0%) | 16 (3.3%) |
| twenties | Twenties | 5,230 (27.4%) | 102 (20.8%) |
| thirties | Thirties | 6,086 (31.8%) | 32 (6.5%) |
| fourties | Fourties | 1,723 (9.0%) | 16 (3.3%) |
| fifties | Fifties | 255 (1.3%) | 2 (0.4%) |
| sixties | Sixties | 99 (0.5%) | 2 (0.4%) |
| seventies | Seventies | - | - |
| eighties | Eighties | - | - |
| nineties | Nineties | - | - |
| - | Unspecified | 5,541 (29.0%) | 338 (68.8%) |

*Age declared: 13,577 of 19,118 clips (71.0%), 153 of 491 speakers (31.2%)*

## Data splits for modelling

**Clip buckets**

| Bucket | Clips |
|---|---|
| Validated | 10,923 (57.1%) |
| Invalidated | 857 (4.5%) |
| Other | 7,338 (38.4%) |

**Training splits**

| Split | Clips |
|---|---|
| Train | 4,907 (44.9%) |
| Dev | 2,622 (24.0%) |
| Test | 3,317 (30.4%) |

*Training split coverage: 10,846 of 10,923 validated clips (99.3%)*

The dataset contains 10923 validated, 857 invalidated, and 7338 unresolved clips. The average clip duration is 5.055 seconds.

## Text corpus

**Validated sentences:** 32,207

| Category | Count |
|---|---|
| Unvalidated sentences | 9,963 |
| Pending sentences | 9,956 |
| Rejected sentences | 7 |
| Reported sentences | 147 |

The corpus contains 42,170 sentences: 32,207 validated and 9,963 unvalidated (9,956 pending review, 7 rejected), with 147 reported for review.

### Sample

There follows a randomly selected sample of five sentences from the corpus.

1. *मुझे नहीं लगता कि टॉम टेस्ट में पास होगा।*
2. *जानें गर्भावस्था में क्यों नहीं खानी चाहिए पैरासिटामॉल*
3. *चिट्ठी किसने लिखी?*
4. *'जय श्री राम' नहीं बोलने पर मुस्लिम युवक की पिटाई, टोपी उतारने की कोशिश*
5. *उसके साथ रास्ते पर कुछ हुआ होगा।*

### Sources

| Source | Sentences |
|---|---|
| sentence-collector | 32,033 (99.5%) |
| Other | 174 (0.5%) |

### Fields

#### Clips

Each row of a `tsv` file represents a single audio clip, and contains the following information:

- `client_id` - hashed UUID of a given user
- `path` - relative path of the audio file
- `sentence` - the sentence to be read aloud
- `sentence_id` - unique identifier for the sentence
- `sentence_domain` - domain classification(s) of the sentence
- `up_votes` - number of people who said audio matches the text
- `down_votes` - number of people who said audio does not match text
- `age` - age of the speaker[^1]
- `gender` - gender of the speaker[^1]
- `accents` - accents of the speaker[^1]
- `variant` - variant of the language[^1]
- `locale` - locale code of the language
- `segment` - if sentence belongs to a custom dataset segment, it will be listed here

[^1]: For a full list of age, gender, and accent options, see the [demographics spec](https://github.com/common-voice/common-voice/blob/main/web/src/stores/demographics.ts). These will only be reported if the speaker opted in to provide that information.

#### `validated_sentences.tsv`

The `validated_sentences.tsv` file contains one row per validated sentence in the text corpus:

- `sentence_id` - unique identifier for the sentence
- `sentence` - the sentence text
- `variant` - the variant of the language
- `sentence_domain` - the domain(s) the sentence belongs to
- `source` - the source the sentence was collected from
- `is_used` - whether the sentence is still in circulation for recording
- `clips_count` - number of clips recorded for this sentence

#### `unvalidated_sentences.tsv`

The `unvalidated_sentences.tsv` file contains one row per unvalidated sentence in the text corpus:

- `sentence_id` - unique identifier for the sentence
- `sentence` - the sentence text
- `variant` - the variant of the language
- `sentence_domain` - the domain(s) the sentence belongs to
- `source` - the source the sentence was collected from
- `up_votes` - number of upvotes the sentence received
- `down_votes` - number of downvotes the sentence received
- `status` - current status of the sentence (`pending` or `rejected`)

## Get involved

### Community links

- [Common Voice translators on Pontoon](https://pontoon.mozilla.org/hi/common-voice/contributors/)
- [Common Voice Communities](https://github.com/common-voice/common-voice/blob/main/docs/COMMUNITIES.md)

### Discussions

- [Common Voice on Matrix](https://chat.mozilla.org/#/room/#common-voice:mozilla.org)
- [Common Voice on Discourse](https://discourse.mozilla.org/t/about-common-voice-readme-first/17218)
- [Common Voice on Discord](https://discord.gg/9QTj9zwn)
- [Common Voice on Telegram](https://t.me/mozilla_common_voice)

### Contribute

- [Speak](https://commonvoice.mozilla.org/hi/speak)
- [Write](https://commonvoice.mozilla.org/hi/write)
- [Listen](https://commonvoice.mozilla.org/hi/listen)
- [Review](https://commonvoice.mozilla.org/hi/review)

## Licence

This dataset is released under the [Creative Commons Zero (CC-0)](https://creativecommons.org/public-domain/cc0/) licence. By downloading this data you agree to not determine the identity of speakers in the dataset.
