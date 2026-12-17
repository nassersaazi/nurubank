from wagtail import blocks
from wagtail.blocks.struct_block import StructBlockValidationError
from wagtail.contrib.table_block.blocks import TableBlock
from wagtail.documents.blocks import DocumentChooserBlock
from wagtail.images.blocks import ImageBlock

RICH_TEXT_FEATURES = [
    "h2",
    "h3",
    "bold",
    "italic",
    "link",
    "ol",
    "ul",
    "hr",
    "blockquote",
]


class LinkBlock(blocks.StructBlock):
    """A link to either an internal page or an external URL. Exactly one."""

    label = blocks.CharBlock(max_length=60)
    page = blocks.PageChooserBlock(required=False)
    url = blocks.URLBlock(required=False, label="External URL")

    class Meta:
        icon = "link"
        template = "blocks/link.html"
        label = "Link"

    def clean(self, value):
        result = super().clean(value)
        if not result.get("page") and not result.get("url"):
            raise StructBlockValidationError(
                non_block_errors=["Choose a page or enter an external URL."]
            )
        if result.get("page") and result.get("url"):
            raise StructBlockValidationError(
                non_block_errors=["Choose a page or a URL, not both."]
            )
        return result

    def get_context(self, value, parent_context=None):
        context = super().get_context(value, parent_context)
        page = value.get("page")
        context["href"] = page.url if page else value.get("url")
        return context


class CTABlock(blocks.StructBlock):
    heading = blocks.CharBlock(max_length=120)
    text = blocks.TextBlock(required=False, max_length=400)
    link = LinkBlock()

    class Meta:
        icon = "bullhorn"
        template = "blocks/cta.html"
        label = "Call to action"


class CardBlock(blocks.StructBlock):
    image = ImageBlock(required=False)
    title = blocks.CharBlock(max_length=120)
    text = blocks.TextBlock(required=False, max_length=300)
    link = LinkBlock(required=False)


class SectionBlock(blocks.StructBlock):
    """A titled landing-page section: heading, intro, optional "see all" link,
    and a row of cards. Optionally tinted, optionally numbered as steps."""

    heading = blocks.CharBlock(max_length=120)
    intro = blocks.TextBlock(required=False, max_length=300)
    link = LinkBlock(required=False, help_text='e.g. "See all products"')
    cards = blocks.ListBlock(CardBlock())
    numbered = blocks.BooleanBlock(
        required=False, help_text="Number the cards as steps (1, 2, 3...)."
    )
    tinted = blocks.BooleanBlock(required=False, help_text="Light green background.")

    class Meta:
        icon = "doc-full-inverse"
        template = "blocks/section.html"
        label = "Section with cards"


class StatBlock(blocks.StructBlock):
    value = blocks.CharBlock(max_length=16, help_text="e.g. 24, 180k, 99%")
    label = blocks.CharBlock(max_length=60)


class AccordionItemBlock(blocks.StructBlock):
    question = blocks.CharBlock(max_length=200)
    answer = blocks.RichTextBlock(features=["bold", "italic", "link", "ol", "ul"])


class DocumentItemBlock(blocks.StructBlock):
    document = DocumentChooserBlock()
    title = blocks.CharBlock(max_length=120)
    description = blocks.TextBlock(required=False, max_length=300)


class ContentStreamBlock(blocks.StreamBlock):
    """The shared body vocabulary. Every content page type uses this."""

    rich_text = blocks.RichTextBlock(
        features=RICH_TEXT_FEATURES, template="blocks/rich_text.html"
    )
    image = ImageBlock(template="blocks/image.html")
    cta = CTABlock()
    card_grid = blocks.ListBlock(
        CardBlock(), icon="grip", template="blocks/card_grid.html", label="Card grid"
    )
    section = SectionBlock()
    stats = blocks.ListBlock(
        StatBlock(), icon="table", template="blocks/stats.html", label="Statistics"
    )
    accordion = blocks.ListBlock(
        AccordionItemBlock(),
        icon="list-ul",
        template="blocks/accordion.html",
        label="Accordion / FAQ",
    )
    gallery = blocks.ListBlock(
        ImageBlock(), icon="image", template="blocks/gallery.html", label="Image gallery"
    )
    documents = blocks.ListBlock(
        DocumentItemBlock(),
        icon="doc-full",
        template="blocks/document_list.html",
        label="Downloads",
    )
    table = TableBlock(template="blocks/table.html")

    class Meta:
        required = False


class MenuItemBlock(blocks.StructBlock):
    """One nav entry, optionally with a single level of children."""

    label = blocks.CharBlock(max_length=40)
    page = blocks.PageChooserBlock(required=False)
    url = blocks.URLBlock(required=False, label="External URL")
    children = blocks.ListBlock(
        blocks.StructBlock(
            [
                ("label", blocks.CharBlock(max_length=40)),
                ("page", blocks.PageChooserBlock(required=False)),
                ("url", blocks.URLBlock(required=False, label="External URL")),
            ]
        ),
        required=False,
        label="Dropdown items",
    )

    class Meta:
        icon = "link"
        label = "Menu item"
