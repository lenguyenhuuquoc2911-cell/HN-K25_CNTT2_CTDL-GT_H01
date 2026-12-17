def roi_hang(self, value):
        """PHA 2 (Mục 4.6). Khách tiêm có mã tiêm chủng value rời hàng: bỏ node đầu tiên có giá trị value.
        Có thì trả True, không có thì trả False và hàng giữ nguyên."""
        # PHA_2
        if self.head is None:
            return False

        if self.head.value == value:
            self.head = self.head.next
            if self.head is None:
                self.tail = None
            self._size -= 1
            return True

        prev = self.head
        current = self.head.next
        while current is not None:
            if current.value == value:
                prev.next = current.next
                if current is self.tail:
                    self.tail = prev
                self._size -= 1
                return True
            prev = current
            current = current.next

        return False
