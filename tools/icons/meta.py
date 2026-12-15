"""Icon keys: MAP = key -> (classic Material style, name); BOOKMARK = bookmark picker order; TITLE = picker tooltips."""
# WorkDesk icon key -> (Material style, Material icon name)
O, F = 'outlined', 'filled'
MAP = {
 # app chrome
 'mail': (O,'mail'), 'compose': (O,'edit'), 'filter': (O,'tune'), 'edit': (O,'edit'), 'copy': (O,'content_copy'), 'settings': (O,'settings'),
 'globe': (O,'language'), 'plus': (O,'add'), 'minus': (O,'remove'), 'upload': (O,'upload'), 'video': (O,'videocam'), 'chrome': (O,'open_in_browser'),
 'clock': (O,'schedule'), 'fit': (O,'fit_screen'), 'refresh': (O,'refresh'), 'search': (O,'search'),
 'chevronLeft': (O,'chevron_left'), 'chevronRight': (O,'chevron_right'), 'chevronDown': (O,'expand_more'), 'chevronUp': (O,'expand_less'),
 'first': (O,'first_page'), 'last': (O,'last_page'), 'close': (O,'close'), 'check': (O,'check'), 'back': (O,'arrow_back'), 'forwardNav': (O,'arrow_forward'),
 'minimize': (O,'minimize'), 'maximize': (O,'crop_square'), 'restore': (O,'filter_none'), 'more': (O,'more_vert'), 'menu': (O,'menu'),
 'pin': (O,'push_pin'), 'sync': (O,'sync'), 'offline': (O,'cloud_off'),
 # mail
 'inbox': (O,'inbox'), 'star': (O,'star_border'), 'starFilled': (F,'star'), 'snooze': (O,'snooze'), 'important': (O,'label_important'), 'send': (O,'send'),
 'drafts': (O,'edit_note'), 'allMail': (O,'all_inbox'), 'spam': (O,'report'), 'trash': (O,'delete'), 'folder': (O,'folder'), 'label': (O,'label'),
 'archive': (O,'archive'), 'markRead': (O,'drafts'), 'markUnread': (O,'mark_email_unread'), 'reply': (O,'reply'), 'replyAll': (O,'reply_all'),
 'forward': (O,'forward'), 'print': (O,'print'), 'download': (O,'download'), 'attach': (O,'attach_file'), 'link': (O,'link'), 'unlink': (O,'link_off'),
 'external': (O,'open_in_new'), 'columns': (O,'view_column'), 'select': (O,'check_box_outline_blank'), 'conversation': (O,'forum'),
 'move': (O,'drive_file_move'), 'undo': (O,'undo'), 'redo': (O,'redo'), 'save': (O,'save'),
 'sortAsc': (O,'arrow_upward'), 'sortDesc': (O,'arrow_downward'), 'sortNone': (O,'unfold_more'), 'image': (O,'image'), 'eye': (O,'visibility'),
 # editor
 'bold': (O,'format_bold'), 'italic': (O,'format_italic'), 'underline': (O,'format_underlined'), 'strike': (O,'strikethrough_s'),
 'subscript': (O,'subscript'), 'superscript': (O,'superscript'), 'textColor': (O,'format_color_text'), 'highlight': (O,'format_color_fill'),
 'alignLeft': (O,'format_align_left'), 'alignCenter': (O,'format_align_center'), 'alignRight': (O,'format_align_right'), 'alignJustify': (O,'format_align_justify'),
 'listBullet': (O,'format_list_bulleted'), 'listNumber': (O,'format_list_numbered'), 'indent': (O,'format_indent_increase'), 'outdent': (O,'format_indent_decrease'),
 'quote': (O,'format_quote'), 'code': (O,'code'), 'source': (O,'code'), 'table': (O,'table_chart'), 'hr': (O,'horizontal_rule'), 'clearFormat': (O,'format_clear'),
 'signature': (O,'draw'), 'paragraph': (O,'subject'), 'cursor': (O,'near_me'), 'pen': (O,'brush'), 'textbox': (O,'text_fields'),
 # bookmark library (existing keys stay valid)
 'chat': (O,'chat_bubble'), 'camera': (O,'photo_camera'), 'play': (O,'play_arrow'), 'music': (O,'music_note'), 'heart': (O,'favorite'),
 'thumbsup': (O,'thumb_up'), 'share': (O,'share'), 'users': (O,'group'), 'megaphone': (O,'campaign'), 'hash': (O,'tag'), 'atsign': (O,'alternate_email'),
 'news': (O,'newspaper'), 'cart': (O,'shopping_cart'), 'book': (O,'menu_book'), 'cloud': (O,'cloud'), 'bell': (O,'notifications'), 'phone': (O,'call'),
 'lock': (O,'lock'), 'gamepad': (O,'sports_esports'), 'map': (O,'map'), 'bulb': (O,'lightbulb'), 'rocket': (O,'rocket_launch'),
 'calendar': (O,'event'), 'note': (O,'sticky_note_2'), 'briefcase': (O,'work'), 'home': (O,'home'), 'chart': (O,'bar_chart'),
 'wallet': (O,'account_balance_wallet'), 'puzzle': (O,'extension'), 'tools': (O,'build'),
 # new bookmark icons: generic glyphs for common services (plain Material symbols, not brand marks)
 'whatsapp': (O,'perm_phone_msg'), 'meet': (O,'video_call'), 'gchat': (O,'chat'), 'telegram': (O,'send'), 'sms': (O,'sms'),
 'tasks': (O,'task_alt'), 'checklist': (O,'checklist'), 'todo': (O,'check_circle'), 'contacts': (O,'contacts'),
 'docs': (O,'description'), 'sheets': (O,'grid_on'), 'slides': (O,'slideshow'), 'photos': (O,'photo_library'), 'drive': (O,'add_to_drive'),
 'youtube': (O,'smart_display'), 'translate': (O,'translate'), 'support': (O,'headset_mic'), 'bank': (O,'account_balance'),
 'receipt': (O,'receipt_long'), 'bookmark': (O,'bookmark'), 'timer': (O,'timer'), 'schedule': (O,'event_available'), 'person': (O,'person'),
 'webmail': (O,'alternate_email'), 'conference': (O,'groups'), 'security': (O,'security'), 'shop': (O,'storefront'), 'travel': (O,'flight'),
}
BOOKMARK = ['globe','mail','calendar','meet','gchat','whatsapp','telegram','sms','tasks','checklist','todo','contacts','docs','sheets','slides','drive','photos','youtube',
 'folder','note','briefcase','home','chart','wallet','bank','receipt','tools','star','link','puzzle','chat','phone','video','conference','camera','image','music','play',
 'heart','thumbsup','share','users','person','megaphone','hash','atsign','webmail','news','book','cart','shop','cloud','bell','timer','schedule','bookmark','lock','security',
 'support','translate','gamepad','map','travel','bulb','rocket']
TITLE = {'meet':'Google Meet / video call','gchat':'Google Chat','whatsapp':'WhatsApp / calls & messages','telegram':'Telegram / send','sms':'Messages',
 'tasks':'Tasks','checklist':'Checklist','todo':'To Do','contacts':'Contacts','docs':'Docs','sheets':'Sheets','slides':'Slides','drive':'Drive','photos':'Photos',
 'youtube':'Video','translate':'Translate','support':'Support','bank':'Bank','receipt':'Invoices','bookmark':'Bookmark','timer':'Timer','schedule':'Scheduled event',
 'person':'Person','webmail':'Webmail','conference':'Conference / group call','security':'Security','shop':'Shop','travel':'Travel','calendar':'Calendar',
 'mail':'Mail','chat':'Chat','video':'Video','note':'Notes','tools':'Tools','chart':'Charts','wallet':'Wallet','users':'People','map':'Maps','cloud':'Cloud'}

